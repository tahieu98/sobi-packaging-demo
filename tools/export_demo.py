#!/usr/bin/env python3
"""Export public Sobi content; runtime output is plain HTML/CSS/JavaScript.
Optional regeneration: /tmp/sobi-demo-tools/bin/python tools/export_demo.py
Requires beautifulsoup4. Reads only public HTTP pages and public theme/media files.
"""
from pathlib import Path
from urllib.parse import urlsplit, urljoin, unquote, quote, parse_qs, urlencode
from urllib.request import urlopen
from urllib.error import HTTPError
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from tempfile import NamedTemporaryFile
from bs4 import BeautifulSoup
import json, re, shutil, posixpath, datetime, hashlib, argparse

parser = argparse.ArgumentParser(description=__doc__)
export_mode = parser.add_mutually_exclusive_group()
export_mode.add_argument('--sync-order-2', action='store_true', help='Refresh product sizes, card tags, archives and the two public quote forms.')
export_mode.add_argument('--sync-order-91', action='store_true', help='Sync reviewed CSH and SM product pages, their groups and matrix assets.')
export_mode.add_argument('--only', action='append', default=[], help='Export this route only; repeat for a batch. Preserve other page bodies and existing catalogue/blog data.')
export_mode.add_argument('--contacts-only', action='store_true', help='Refresh shared contact blocks from the public WordPress homepage.')
export_mode.add_argument('--sync-catalogue', action='store_true', help='Refresh the public catalogue, products and category navigation.')
export_mode.add_argument('--sync-product-galleries', action='store_true', help='Refresh product galleries and their public media from WordPress.')
export_mode.add_argument('--sync-product-content', action='store_true', help='Refresh product content tabs and their public media from WordPress.')
export_mode.add_argument('--sync-audit', action='store_true', help='Refresh the shared layout, homepage and public quote form hints.')
export_mode.add_argument('--sync-blog-editorial', action='store_true', help='Refresh Blog articles, category editorials and team pages.')
export_mode.add_argument('--sync-category-editorial', metavar='ROUTE', action='append', default=[], help='Sync the SEO article on an exported product category page. Repeat for multiple routes.')
export_mode.add_argument('--sync-team', action='store_true', help='Refresh team pages and their public media from WordPress.')
parser.add_argument('--catalogue-routes', type=Path, help='Route manifest emitted by order-40-catalogue.php export.')
export_mode.add_argument('--sync-quotes', action='store_true', help='Refresh product quote lists, forms, footer and policies.')
export_mode.add_argument('--sync-banner', action='store_true', help='Refresh the homepage campaign and shared theme CSS/JS only.')
args = parser.parse_args()
route_manifest = json.loads(args.catalogue_routes.read_text(encoding='utf-8-sig')) if args.catalogue_routes else None
selected_routes = set(args.only)

OUT = Path(__file__).resolve().parents[1]
SITE = 'http://sobi-packaging.test/'
RUNTIME = Path('/Applications/XAMPP/sobi-packaging/website')
if args.sync_order_91 or args.sync_order_2:
    RUNTIME = Path('G:/laragon/www/sobi-packaging')
THEME = RUNTIME / 'wp-content/themes/sobi-flatsome/assets'
MARKER = '__SOBI_ROOT__'
MEDIA = set()

def fetch_bytes(url, allow_404=False):
    try:
        with urlopen(url, timeout=30) as response:
            return response.read()
    except HTTPError as error:
        if allow_404 and error.code == 404:
            return error.read()
        raise

def fetch(url):
    return fetch_bytes(url, allow_404=True).decode('utf-8')

def api(endpoint):
    return json.loads(fetch(SITE+'wp-json/wp/v2/'+endpoint+'?per_page=100'))

def soup(text): return BeautifulSoup(text, 'html.parser')


def render_static_html(doc):
    # Reparse after moving fragments so adjacent whitespace is serialized consistently.
    return str(soup(re.sub(r'(?m)^[ \t]+$', '', str(doc))))


def refresh_public_contacts():
    """Update shared contact markup without re-exporting pages or assets."""
    selectors = (
        '#header .sobi-business-info',
        '#header .sobi-header-hotline',
        '#footer .sobi-footer-contact',
        '#footer .sobi-footer-social',
    )
    homepage = soup(fetch(SITE))
    fragments = {}
    for selector in selectors:
        block = homepage.select_one(selector)
        if block is None or not block.get_text(strip=True):
            raise RuntimeError(f'Missing public contact markup: {selector}')
        for element in [block, *block.find_all(True)]:
            if element.name not in {'a', 'br', 'div', 'i', 'nav', 'p', 'span'}:
                raise RuntimeError(f'Unexpected element in {selector}: {element.name}')
            if set(element.attrs) - {'aria-hidden', 'aria-label', 'class', 'href', 'rel', 'target'}:
                raise RuntimeError(f'Unexpected contact attributes in {selector}')
            if element.name == 'a' and urlsplit(element.get('href', '')).scheme not in {'https', 'mailto', 'tel'}:
                raise RuntimeError(f'Unexpected contact link in {selector}')
        fragments[selector] = str(block)

    updated = {}
    for output in sorted(OUT.rglob('*.html')):
        raw = output.read_text(encoding='utf-8')
        doc = soup(raw)
        route_meta = doc.select_one('meta[name="sobi-route"]')
        if route_meta is None:
            continue
        for selector, fragment in fragments.items():
            block = doc.select_one(selector)
            if block is None:
                raise RuntimeError(f'Missing contact block in {output}: {selector}')
            block.replace_with(soup(fragment).find())
        sync_quick_contacts(doc, homepage, route_meta['content'])
        rendered = render_static_html(doc)
        if raw != rendered:
            updated[output] = rendered
    for output, rendered in updated.items():
        output.write_bytes(rendered.encode('utf-8'))
    print(f'Updated contact markup on {len(updated)} pages.')


def route(url): return unquote(urlsplit(url).path.removeprefix('/sobi-packaging/')).strip('/')+'/' if urlsplit(url).path.removeprefix('/sobi-packaging/').strip('/') else ''

PUBLIC_THEME = 'wp-content/themes/sobi-flatsome/assets/'
STYLE_FILES = ['assets/css/base.css', 'assets/css/tables.css', 'assets/theme/sobi.css',
               'assets/theme/conversion.css', 'assets/theme/header-audit.css',
               'assets/theme/quick-contact.css', 'assets/theme/home-audit.css', 'assets/css/demo.css']
SCRIPT_FILES = ['assets/js/data.js', 'assets/js/sobi.js', 'assets/theme/quick-contact.js', 'assets/js/demo.js', 'assets/theme/quote-list.js']


def make_demo_script(js):
    start = js.index("    form.addEventListener('submit', async (event) => {")
    end = js.index('    if (inBuilder) {', start)
    js = js[:start] + '    // Demo submissions are handled by demo.js without a network request.\n' + js[end:]
    return js.replace('navigator.clipboard.writeText(button.dataset.copyUrl)',
                      'navigator.clipboard.writeText(location.href.split("?")[0])')

def relative_root(path):
    if path=='404.html' or not path:return './'
    return '../'*len(path.strip('/').split('/'))

@cache
def refresh_upload(suffix):
    media_dir = OUT / 'assets/media'
    target = (media_dir / suffix).resolve()
    if not target.is_relative_to(media_dir.resolve()) or '\\' in suffix or '..' in suffix.split('/'):
        raise ValueError(f'Invalid upload path: {suffix}')
    content = fetch_bytes(SITE + 'wp-content/uploads/' + quote(suffix, safe='/.-_'))
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.is_file() or target.read_bytes() != content:
        staged = None
        try:
            with NamedTemporaryFile(dir=target.parent, delete=False) as temporary:
                staged = Path(temporary.name)
                temporary.write(content)
            staged.replace(target)
        finally:
            if staged is not None:
                staged.unlink(missing_ok=True)
    return hashlib.sha256(content).hexdigest()[:12]


def local_asset(url):
    parts=urlsplit(url)
    path=unquote(parts.path)
    if parts.netloc and parts.netloc!=urlsplit(SITE).netloc:return None
    if '/wp-content/themes/sobi-flatsome/assets/' in path:
        return 'assets/theme/'+path.split('/wp-content/themes/sobi-flatsome/assets/',1)[1]
    if '/wp-content/uploads/' in path:
        suffix=path.split('/wp-content/uploads/',1)[1]
        source=RUNTIME/'wp-content/uploads'/suffix
        target=OUT/'assets/media'/suffix
        if not target.exists():
            target.parent.mkdir(parents=True,exist_ok=True)
            if source.is_file():
                shutil.copyfile(source,target)
            elif args.sync_audit or args.sync_catalogue or args.sync_blog_editorial or args.sync_team or args.sync_quotes:
                target.write_bytes(fetch_bytes(SITE+'wp-content/uploads/'+quote(suffix,safe='/.-_')))
            else:
                raise RuntimeError(f'Missing public media: {suffix}')
        MEDIA.add('assets/media/'+suffix)
        return 'assets/media/'+suffix
    return None

def rewrite_url(url,path='',template=False, *, refresh_uploads=False):
    if not url or url.startswith(('#','mailto:','tel:','data:')): return url
    if url.startswith('/') and not url.startswith('//'):
        url = SITE + url.lstrip('/').removeprefix('sobi-packaging/')
    prefix=MARKER if template else relative_root(path)
    parts=urlsplit(url)
    if refresh_uploads and parts.netloc == urlsplit(SITE).netloc:
        upload = unquote(parts.path).partition('/wp-content/uploads/')[2]
        if upload:
            return prefix + 'assets/media/' + quote(upload, safe='/.-_') + '?v=' + refresh_upload(upload)
    asset=local_asset(url)
    if asset:return prefix+quote(asset,safe='/.-_')
    if parts.netloc!=urlsplit(SITE).netloc:return url
    if not parts.path.startswith(urlsplit(SITE).path):return url
    dest=route(url);query=parts.query
    if route_manifest:
        target = route_manifest['aliases'].get(dest)
        fields = parse_qs(query, keep_blank_values=True)
        if dest == 'san-pham/' and fields.get('nhom'):
            target = route_manifest['groups'].get(fields['nhom'][0])
            if target:
                fields.pop('nhom', None)
                if fields.get('tim'):
                    fields['tim_mau'] = fields.pop('tim')
        if target:
            redirect = urlsplit(target)
            dest = redirect.path
            fields.update(parse_qs(redirect.query))
            query = urlencode(fields, doseq=True)
    # Blog numbered URLs use the same HTML and browser-side pagination.
    m=re.search(r'^(.*?)/?page/(\d+)/$',dest)
    if m and not dest.startswith('doi-ngu/'):
        dest=m.group(1).strip('/')+'/'
        q=parse_qs(query);q['trang']=[m.group(2)];query=urlencode(q,doseq=True)
    if dest not in known:
        if dest=='':pass
        elif dest.startswith(('wp-admin','wp-json')) or dest.endswith('.php'):return '#'
        else:return prefix+'404.html'
    result=prefix+(quote(dest,safe='/.-_') if dest else '')+'index.html'
    if query:result+='?'+query
    if parts.fragment:result+='#'+parts.fragment
    return result

def rewrite_tree(tree,path='',template=False, *, refresh_uploads=False):
    def rewrite(url):
        return rewrite_url(url, path, template, refresh_uploads=refresh_uploads)

    tags = tree.find_all(True)
    if not isinstance(tree, BeautifulSoup):
        tags.insert(0, tree)
    for tag in tags:
        for attr in ['href','src','poster','action','data-video-src','data-copy-url','data-sobi-native-share']:
            if tag.has_attr(attr):tag[attr]=rewrite(tag[attr])
        if tag.has_attr('srcset'):
            pieces=[]
            for entry in tag['srcset'].split(','):
                p=entry.strip().split()
                if p:pieces.append(rewrite(p[0])+(' '+p[1] if len(p)>1 else ''))
            tag['srcset']=', '.join(pieces)
        if tag.has_attr('style'):
            tag['style']=re.sub(r'url\([\'\"]?(.*?)[\'\"]?\)',lambda m:'url("'+rewrite(m.group(1))+'")',tag['style'])
    for style in tree.find_all('style'):
        style.string=re.sub(r'url\([\'\"]?(.*?)[\'\"]?\)',lambda m:'url("'+rewrite(m.group(1))+'")',style.get_text())
    return tree


def static_quote_forms(doc):
    for form in doc.select('.sobi-quote-form'):
        form['data-demo-form'] = 'quote'
        form['action'] = '#'
        # Without the demo script, never send form data in the page URL.
        form['method'] = 'dialog'
        for field in form.select('input[type="hidden"]'):
            field.unwrap()
        for honeypot in form.select('.sobi-honeypot'):
            honeypot.decompose()
        note = doc.new_tag('p', attrs={'class': 'sobi-demo-form-note'})
        note.string = 'Bản demo: thông tin và file chỉ được xử lý trên thiết bị của bạn, không gửi đến Sobi.'
        form.insert_before(note)


def copy_quote_hints(doc, source):
    for form, source_form in zip(doc.select('.sobi-quote-form'), source.select('.sobi-quote-form'), strict=True):
        for field in source_form.select('[name][placeholder], [name][pattern]'):
            target = form.find(attrs={'name': field['name']})
            for attribute in ('placeholder', 'pattern'):
                if field.has_attr(attribute):
                    target[attribute] = field[attribute]
        form.select_one('[name="province"] option[value=""]').string = source_form.select_one(
            '[name="province"] option[value=""]').get_text()


def stabilize_builder_ids(main, prefix='sobi-home-layout', *, include_accordions=False):
    """Give generated layout IDs stable names and keep their inline styles."""
    prefixes = 'section_|image_|row-|col-|text-'
    if include_accordions:
        prefixes += '|accordion-'
    ids = {}
    for element in main.find_all(id=re.compile(rf'^(?:{prefixes})\d+$')):
        source_id = element['id']
        static_id = f'{prefix}-{len(ids) + 1}'
        ids[source_id] = static_id
        element['id'] = static_id
    for style in main.find_all('style'):
        style.string = re.sub(r'#([\w-]+)', lambda match: '#' + ids.get(match[1], match[1]),
                              style.get_text())


def sync_quick_contacts(doc, source, path):
    back_top = doc.select_one('[data-back-top]')
    for old_bar in doc.select('.sobi-mobile-quote'):
        old_bar.decompose()
    for selector in ('[data-quick-desktop]', '[data-quick-mobile]'):
        existing = doc.select_one(selector)
        block = source.select_one(selector)
        if block:
            copy = rewrite_tree(soup(str(block)).find(), path)
            if existing:
                existing.replace_with(copy)
            else:
                back_top.insert_before(copy)
                back_top.insert_before('\n')
        elif existing:
            existing.decompose()


def versioned_asset(path, asset):
    version = hashlib.sha256((OUT/asset).read_bytes()).hexdigest()[:12]
    return relative_root(path) + asset + '?v=' + version


def install_assets(doc, path):
    icon = doc.head.select_one('link[rel="icon"]')
    noscript = doc.body.find('noscript', recursive=False)
    catalogue_styles = []
    if doc.select_one('.sobi-category-content, .sobi-product-detail, .sobi-catalog'):
        catalogue_styles = ['assets/theme/product-category.css', 'assets/theme/catalog-pages.css', 'assets/theme/ux-layouts.css']
    if doc.select_one('.sobi-archive, .sobi-catalogue-facets'):
        catalogue_styles.append('assets/theme/category-archive.css')
    if doc.select_one('[data-sobi-models], .sobi-model-price'):
        catalogue_styles.append('assets/theme/model-specs.css')
    if doc.select_one('.sobi-article-toc'):
        catalogue_styles.append('assets/theme/blog-toc.css')
    for asset in [*STYLE_FILES, *catalogue_styles]:
        if asset.endswith('home-audit.css') and path:
            continue
        link = doc.new_tag('link', rel='stylesheet', href=versioned_asset(path, asset))
        if icon:
            icon.insert_before(link)
        else:
            doc.head.append(link)
    scripts = list(SCRIPT_FILES)
    if doc.select_one('[data-sobi-models], .sobi-model-price'):
        scripts.append('assets/theme/model-specs.js')
    if doc.select_one('.sobi-archive'):
        scripts.extend(['assets/js/category-archive.js', 'assets/theme/category-archive.js'])
    if doc.select_one('.sobi-toc-sticky'):
        scripts.append('assets/theme/blog-toc.js')
    for asset in scripts:
        script = doc.new_tag('script', src=versioned_asset(path, asset), defer='')
        if noscript:
            noscript.insert_before(script)
        else:
            doc.body.append(script)


def prepare_article_for_demo(doc):
    author = doc.select_one('.sobi-article-byline [data-sobi-author]')
    if author and not author.a:
        author.string = 'Sobi'
        avatar = doc.select_one('.sobi-article-avatar')
        if avatar and not avatar.img:
            avatar.string = 'S'
    for anchor in doc.select('.sobi-article-share a[href*="facebook.com/sharer/"]'):
        anchor['data-demo-share'] = 'facebook'
        anchor['href'] = 'https://www.facebook.com/sharer/sharer.php'


EXCLUDED_TEAM_ROUTES = {'doi-ngu/ho-so-minh-hoa/'}


def team_snapshots():
    pages = {'doi-ngu/': soup(fetch_bytes(SITE + 'doi-ngu/'))}
    pending = ['doi-ngu/']
    while pending:
        path = pending.pop()
        main = pages[path].select_one('main')
        for link in main.select('.sobi-team-grid h2 a, .sobi-pagination a[href]'):
            target = route(link['href'])
            if target in EXCLUDED_TEAM_ROUTES:
                continue
            if target.startswith('doi-ngu/') and target not in pages:
                pages[target] = soup(fetch_bytes(SITE + target))
                if pages[target].select_one('.sobi-team-grid'):
                    pending.append(target)
    return pages


def team_page(snapshot, path):
    doc = soup((OUT / 've-sobi/index.html').read_bytes())
    for selector in ('#header', '#footer', 'main'):
        block = snapshot.select_one(selector)
        if selector == 'main':
            for link in block.select('.sobi-team-grid h2 a'):
                if route(link['href']) in EXCLUDED_TEAM_ROUTES:
                    link.find_parent('article', class_='sobi-team-member').decompose()
        for item in block.select('script, .post-edit-link, .block-edit-link'):
            item.decompose()
        doc.select_one(selector).replace_with(rewrite_tree(block, path, refresh_uploads=selector == 'main'))
    sync_quick_contacts(doc, snapshot, path)
    doc.title.string = snapshot.title.get_text() + ' · Demo'
    doc.body['class'] = [*snapshot.body.get('class', []), 'sobi-static-demo']
    doc.select_one('meta[name="sobi-route"]')['content'] = path
    doc.select_one('meta[name="sobi-root"]')['content'] = relative_root(path)
    doc.select_one('link[rel="icon"]')['href'] = relative_root(path) + 'assets/theme/images/sobi-site-icon.png'
    description = snapshot.select_one('meta[name="description"]')
    doc.select_one('meta[name="description"]')['content'] = description.get('content', '') if description else ''
    return doc


def sync_category_editorial(doc, snapshot, path, *, refresh_uploads=False):
    old = doc.select_one('.sobi-category-seo-article')
    source = snapshot.select_one('.sobi-category-seo-article')
    if not source:
        if old:
            old.decompose()
        return
    if old:
        old.replace_with(rewrite_tree(source, path, refresh_uploads=refresh_uploads))
        return
    anchor_selector = '.sobi-archive-layout' if 'sobi-archive-wrap' in source['class'] else '.sobi-custom-callout-wrap'
    anchor = doc.select_one(f'.sobi-category-content > {anchor_selector}')
    if anchor is None:
        raise RuntimeError(f'Missing category layout for the SEO article: {path}')
    anchor.insert_after(rewrite_tree(source, path, refresh_uploads=refresh_uploads))


def ensure_category_toc_assets(doc, path):
    if doc.select_one('.sobi-category-seo-article .sobi-article-toc'):
        asset = 'assets/theme/blog-toc.css'
        if not doc.head.select_one(f'link[href*="{asset}"]'):
            doc.head.append(doc.new_tag('link', rel='stylesheet', href=versioned_asset(path, asset)))
    if doc.select_one('.sobi-category-seo-article .sobi-toc-sticky'):
        asset = 'assets/theme/blog-toc.js'
        if not doc.body.select_one(f'script[src*="{asset}"]'):
            doc.body.append(doc.new_tag('script', src=versioned_asset(path, asset), defer=''))


def sync_selected_category_editorials():
    manifest = json.loads((OUT / 'docs/content-manifest.json').read_bytes())
    known.update(page.removesuffix('index.html') for page in manifest['pages'])
    updated = {}
    routes = dict.fromkeys(value.strip('/') + '/' for value in args.sync_category_editorial)
    for path in routes:
        if path not in known:
            raise RuntimeError(f'Category route is missing from the demo: {path}')
        output = OUT / path / 'index.html'
        original = output.read_bytes()
        doc = soup(original)
        if not doc.select_one('.sobi-category-content'):
            raise RuntimeError(f'Not an exported product category: {path}')
        snapshot = soup(fetch_bytes(SITE + path))
        if not snapshot.select_one('.sobi-category-seo-article'):
            raise RuntimeError(f'No published category SEO article in WordPress: {path}')
        sync_category_editorial(doc, snapshot, path, refresh_uploads=True)
        ensure_category_toc_assets(doc, path)
        rendered = render_static_html(doc).encode('utf-8')
        if rendered != original:
            updated[output] = rendered
    for output, rendered in updated.items():
        output.write_bytes(rendered)
    print(f'Synchronized {len(routes)} category SEO article route(s).')


def sync_blog_editorial(files, team_index):
    """Refresh public Blog articles and category SEO articles."""
    data_file = OUT / 'assets/js/data.js'
    data = json.loads(data_file.read_text(encoding='utf-8').split(' = ', 1)[1].rstrip(';\n'))
    articles = {post['route'] for post in data['posts']} | {'blog/hello-world/'}
    search = {entry['route']: entry for entry in data['search']}
    category_paths = set()
    for output in files:
        if b'sobi-category-seo-article' in output.read_bytes():
            category_paths.add(output.relative_to(OUT).as_posix().removesuffix('index.html'))
    footer_team = team_index.select_one('#footer .sobi-footer-team')
    assets = {}
    for name in ('sobi.css', 'conversion.css', 'blog-toc.css', 'blog-toc.js', 'sobi.js'):
        content = fetch_bytes(SITE + PUBLIC_THEME + name).rstrip() + b'\n'
        path = 'assets/theme/' + name
        if name == 'sobi.js':
            path = 'assets/js/sobi.js'
            content = make_demo_script(content.decode('utf-8')).encode('utf-8')
        (OUT / path).write_bytes(content)
        assets[path] = hashlib.sha256(content).hexdigest()[:12]

    source_paths = sorted(articles | category_paths)
    with ThreadPoolExecutor(max_workers=4) as pool:
        snapshots = dict(zip(source_paths, pool.map(lambda path: soup(fetch_bytes(SITE + path)), source_paths)))
    for output in files:
        original = output.read_bytes()
        path = output.relative_to(OUT).as_posix().removesuffix('index.html')
        if path.startswith('doi-ngu/'):
            continue
        doc = soup(original)
        if path in articles:
            source = snapshots[path].select_one('article.sobi-article')
            if source is None:
                raise RuntimeError(f'Missing WordPress article: {path}')
            # Keep the demo's comment form, including its local-only behavior.
            comments = doc.select_one('.sobi-article-comments')
            for original in source.select('.sobi-article-comments, script, .block-edit-link'):
                original.decompose()
            if comments:
                comments.extract()
            stabilize_builder_ids(source, 'sobi-demo-article')
            prepare_article_for_demo(source)
            if path in search:
                search[path]['text'] = source.get_text(' ', strip=True)[:25000]
            # The preserved comment form already points at demo-local destinations.
            rewrite_tree(source, path)
            if comments:
                source.append(comments)
            doc.select_one('article.sobi-article').replace_with(source)
        elif path in category_paths:
            sync_category_editorial(doc, snapshots[path], path)
        footer_menu = doc.select_one('#footer .sobi-footer-links')
        if footer_menu and footer_team:
            link = rewrite_tree(soup(str(footer_team)).find(), path)
            existing = doc.select_one('#footer .sobi-footer-team')
            if existing:
                existing.replace_with(link)
            else:
                footer_menu.insert_after(link)
        if path in snapshots:
            for tag in doc.select('head link[rel=stylesheet], script[src]'):
                tag.decompose()
            install_assets(doc, path)
        body = render_static_html(doc)
        for asset, version in assets.items():
            body = re.sub(r'(' + re.escape(asset) + r'\?v=)[0-9a-f]{12}', lambda match: match[1] + version, body)
        if body.encode('utf-8') != original:
            output.write_bytes(body.encode('utf-8'))

    data['search'] = list(search.values())
    contents = 'window.SOBI_DATA = ' + json.dumps(data, ensure_ascii=False).replace('<', '\\u003c') + ';\n'
    data_file.write_bytes(contents.encode('utf-8'))
    version = hashlib.sha256(data_file.read_bytes()).hexdigest()[:12]
    for output in OUT.rglob('*.html'):
        body = output.read_bytes()
        updated = re.sub(rb'(assets/js/data\.js\?v=)[0-9a-f]{12}', lambda match: match[1] + version.encode(), body)
        if body != updated:
            output.write_bytes(updated)
    print(f'Synchronized {len(articles)} Blog articles and {len(category_paths)} category SEO articles.')


def sync_editorials():
    manifest_file = OUT / 'docs/content-manifest.json'
    manifest = json.loads(manifest_file.read_bytes())
    known.update(path.removesuffix('index.html') for path in manifest['pages'])
    team = team_snapshots()
    stale_team_paths = {path for path in known if path.startswith('doi-ngu/')} - team.keys()
    known.difference_update(stale_team_paths)
    known.update(team)

    if args.sync_blog_editorial:
        sync_blog_editorial([OUT / output for output in manifest['pages']], team['doi-ngu/'])

    rendered = {}
    for path, snapshot in team.items():
        doc = team_page(snapshot, path)
        for tag in doc.select('head link[rel=stylesheet], script[src]'):
            tag.decompose()
        install_assets(doc, path)
        rendered[OUT / path / 'index.html'] = render_static_html(doc).encode('utf-8')

    for output, content in rendered.items():
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(content)
    for path in stale_team_paths:
        (OUT / path / 'index.html').unlink(missing_ok=True)

    manifest['pages'] = sorted(path + 'index.html' for path in known if path != '404.html')
    if (OUT / '404.html').is_file():
        manifest['pages'].insert(0, '404.html')
    manifest['media_files'] = sum(asset.is_file() for asset in (OUT / 'assets/media').rglob('*'))
    manifest_file.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
    print(f'Synchronized {len(team)} team pages.')


def sync_public_audit():
    """Update the audited public UI using the export's existing route map."""
    exports = {}
    for output in sorted(OUT.rglob('*.html')):
        doc = soup(output.read_text(encoding='utf-8'))
        route_meta = doc.select_one('meta[name="sobi-route"]')
        if route_meta:
            exports[route_meta['content']] = (output, doc)
    known.update(exports)
    # Share the homepage chrome on the demo-only search page.
    sources = {
        path: {'search/': '', '404.html': 'sobi-demo-missing-page/'}.get(path, path)
        for path in exports
    }
    source_paths = list(dict.fromkeys(sources.values()))
    with ThreadPoolExecutor(max_workers=5) as pool:
        snapshots = dict(zip(source_paths, pool.map(lambda path: soup(fetch(SITE+path)), source_paths)))

    for name in ('sobi.css', 'conversion.css', 'header-audit.css', 'quick-contact.css',
                 'home-audit.css', 'quick-contact.js', 'icons/messenger.svg', 'quote-list.js', 'sobi.js'):
        content = fetch_bytes(SITE+PUBLIC_THEME+name)
        if name == 'sobi.js':
            (OUT/'assets/js/sobi.js').write_bytes(make_demo_script(content.decode('utf-8')).encode('utf-8'))
        else:
            (OUT/'assets/theme'/name).write_bytes(content.rstrip() + b'\n')

    # Homepage snippets should reflect the audited page in site-wide search.
    data_file = OUT/'assets/js/data.js'
    data = json.loads(data_file.read_text(encoding='utf-8').split(' = ', 1)[1].rstrip(';\n'))
    native_main = snapshots[''].select_one('main')
    homepage = next(entry for entry in data['search'] if entry['route'] == '')
    homepage['title'] = native_main.select_one('h1').get_text(' ', strip=True)
    homepage['text'] = native_main.get_text(' ', strip=True)[:25000]
    data_file.write_bytes(('window.SOBI_DATA = ' + json.dumps(data, ensure_ascii=False).replace('<', '\\u003c') + ';\n').encode('utf-8'))

    rendered = {}
    for path, (output, doc) in exports.items():
        source = snapshots[sources[path]]
        for selector in ('#header', '#footer'):
            source_node = source.select_one(selector)
            if source_node is None:
                raise RuntimeError(f'Missing {selector} on public route {path}')
            fragment = soup(str(source_node)).find()
            doc.select_one(selector).replace_with(rewrite_tree(fragment, path))
        sync_quick_contacts(doc, source, path)

        if path == '':
            main = source.select_one('main')
            for tag in main.select('script, #wpadminbar, #main-menu, .post-edit-link, link, meta'):
                tag.decompose()
            static_quote_forms(source)
            stabilize_builder_ids(main)
            doc.select_one('main').replace_with(rewrite_tree(main, path))
        elif path == 'lien-he/':
            copy_quote_hints(doc, source)
        for tag in doc.select('head link[rel="stylesheet"], script[src]'):
            tag.decompose()
        install_assets(doc, path)
        rendered[output] = render_static_html(doc)

    for output, html in rendered.items():
        output.write_bytes(html.encode('utf-8'))
    print(f'Synchronized the public audit across {len(exports)} pages.')


def prepare_catalogue_accordions(fragment):
    for number, title in enumerate(fragment.select('.accordion-title'), start=1):
        panel = fragment.find(id=title.get('aria-controls'))
        title.name = 'button'
        title['type'] = 'button'
        title['id'] = f'demo-faq-{number}-title'
        title.attrs.pop('href', None)
        for toggle in title.select('button.toggle'):
            toggle.name = 'span'
            toggle['aria-hidden'] = 'true'
            toggle.attrs.pop('aria-label', None)
        if panel:
            panel['id'] = f'demo-faq-{number}'
            title['aria-controls'] = panel['id']
            panel['aria-labelledby'] = title['id']
            panel['role'] = 'region'
            if title.get('aria-expanded') != 'true':
                panel['hidden'] = ''


def sync_product_sections():
    manifest_file = OUT / 'docs/content-manifest.json'
    manifest = json.loads(manifest_file.read_bytes())
    known.update(path.removesuffix('index.html') for path in manifest['pages'])
    outputs = {output: output.read_bytes() for output in sorted(OUT.rglob('*.html'))}
    products = {}
    for output, content in outputs.items():
        doc = soup(content)
        if not doc.select_one('.sobi-product-detail .sobi-detail-grid'):
            continue
        path = doc.select_one('meta[name="sobi-route"]')['content']
        products[path] = (output, doc)
    if not products:
        raise RuntimeError('No exported product detail pages found.')

    def product_snapshot(path):
        doc = soup(fetch_bytes(SITE + path))
        if not doc.select_one('.sobi-product-detail .sobi-detail-grid'):
            raise RuntimeError(f'Product detail is missing from WordPress: {path}')
        return doc

    with ThreadPoolExecutor(max_workers=5) as pool:
        snapshots = dict(zip(products, pool.map(product_snapshot, products)))

    for path, (output, doc) in products.items():
        detail = doc.select_one('.sobi-product-detail')
        grid = detail.select_one('.sobi-detail-grid')
        if args.sync_product_content:
            source = snapshots[path].select_one('.sobi-product-detail > [data-product-content]')
            existing = detail.select_one(':scope > [data-product-content]')
            for node in detail.select(':scope > .sobi-detail-body'):
                node.decompose()
            if source:
                stabilize_builder_ids(source, 'sobi-demo-product-content', include_accordions=True)
                for tag in source.select('script, #wpadminbar, .post-edit-link, link, meta'):
                    tag.decompose()
                prepare_catalogue_accordions(source)
                fragment = rewrite_tree(source, path, refresh_uploads=True)
                if existing:
                    existing.replace_with(fragment)
                else:
                    grid.insert_after('\n', fragment, '\n')
            elif existing:
                existing.decompose()
        else:
            for old_dialog in doc.select('dialog.sobi-gallery:not(.sobi-detail-media dialog)'):
                old_dialog.decompose()
            existing = grid.select_one('.sobi-detail-media')
            source = snapshots[path].select_one('.sobi-detail-media')
            classes = [name for name in grid['class'] if name != 'sobi-detail-grid--text']
            if source:
                gallery = rewrite_tree(source, path, refresh_uploads=True)
                if existing:
                    existing.replace_with(gallery)
                else:
                    grid.insert(0, gallery)
            else:
                if existing:
                    existing.decompose()
                classes.append('sobi-detail-grid--text')
            grid['class'] = classes
        outputs[output] = render_static_html(doc).encode('utf-8')

    assets = {
        'assets/theme/sobi.css': fetch_bytes(SITE + PUBLIC_THEME + 'sobi.css'),
        'assets/theme/catalog-pages.css': fetch_bytes(SITE + PUBLIC_THEME + 'catalog-pages.css'),
        'assets/js/sobi.js': make_demo_script(fetch(SITE + PUBLIC_THEME + 'sobi.js')).encode('utf-8'),
    }
    versions = {}
    for path, content in assets.items():
        content = content.rstrip() + b'\n'
        (OUT / path).write_bytes(content)
        versions[path.encode()] = hashlib.sha256(content).hexdigest()[:12].encode()
    asset_refs = re.compile(
        rb'((?:href|src)="(?:\.\.?/)*)(%s)(?:\?v=[a-f0-9]+)?(?=")'
        % b'|'.join(re.escape(path) for path in versions)
    )
    for output, content in outputs.items():
        updated = asset_refs.sub(
            lambda match: match[1] + match[2] + b'?v=' + versions[match[2]], content
        )
        if output.read_bytes() != updated:
            output.write_bytes(updated)

    manifest['media_files'] = sum(asset.is_file() for asset in (OUT / 'assets/media').rglob('*'))
    manifest_file.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
    section = 'content sections' if args.sync_product_content else 'galleries'
    print(f'Synchronized {section} on {len(products)} product pages.')


def sync_catalogue():
    """Refresh category and product pages from the public site and keep the demo shell."""
    exports = {}
    existing_aliases = set()
    for output in sorted(OUT.glob('**/*.html')):
        doc = soup(output.read_text(encoding='utf-8'))
        route_meta = doc.select_one('meta[name="sobi-route"]')
        if route_meta:
            exports[route_meta['content']] = (output, doc)
        elif doc.select_one('#catalogue-destination') and output.name == 'index.html':
            existing_aliases.add(output.relative_to(OUT).as_posix().removesuffix('index.html'))
    home = soup(fetch(SITE))
    menu = home.select_one('#sobi-mega')
    groups = {
        route(link['href']) for link in menu.select('a[href]')
        if urlsplit(link['href']).path.strip('/') not in ('', 'san-pham')
    }
    products = set(route_manifest['products']) if route_manifest else {r for r in exports if r.startswith('mau-tui/')}
    categories = set(route_manifest['categories']) if route_manifest else groups
    paths = sorted(categories | products | {'san-pham/'})
    redirects = route_manifest['aliases'].copy() if route_manifest else {}
    for path in existing_aliases:
        redirects.setdefault(path, 'san-pham/')
    if any(not urlsplit(target).path for target in redirects.values()):
        raise RuntimeError('The catalogue route manifest contains an empty alias destination.')
    for path in paths:
        redirects.pop(path, None)
    for path in exports:
        if route_manifest and path.startswith(('danh-muc-san-pham/', 'mau-tui/')) and path not in paths:
            redirects.setdefault(path, 'san-pham/')
    for path in redirects:
        exports.pop(path, None)
    known.update(exports.keys() | set(paths) | {'search/'})
    with ThreadPoolExecutor(max_workers=5) as pool:
        snapshots = dict(zip(paths, pool.map(lambda path: soup(fetch_bytes(SITE + path)), paths)))

    for name in ('sobi.css', 'conversion.css', 'home-audit.css', 'product-category.css', 'catalog-pages.css',
                 'category-archive.css', 'ux-layouts.css', 'category-archive.js', 'quote-list.js', 'model-specs.js', 'model-specs.css', 'sobi.js'):
        content = fetch_bytes(SITE + PUBLIC_THEME + name)
        if name == 'sobi.js':
            (OUT / 'assets/js/sobi.js').write_bytes(make_demo_script(content.decode('utf-8')).encode('utf-8'))
        else:
            (OUT / 'assets/theme' / name).write_bytes(content.rstrip() + b'\n')

    def catalogue_pages(first):
        yield first
        for link in first.select('#sobi-archive-results .sobi-pagination a.page-numbers:not(.next):not(.prev)'):
            yield soup(fetch(link['href'].split('#')[0]))

    def archive_snapshot(main, path):
        if not main.select_one('.sobi-archive'):
            return
        grid = main.select_one('#sobi-archive-results .sobi-product-grid')
        if grid is None:
            return
        source_url = SITE + path
        for page in catalogue_pages(main):
            if page is main:
                continue
            for card in page.select('#sobi-archive-results .sobi-product-card'):
                grid.append(card.extract())
        cards = {route(card.select_one('a')['href']): card for card in grid.select('.sobi-product-card')}
        fields = main.select('.sobi-archive-options input[type="checkbox"]')
        if route_manifest:
            exposed_tokens = {f"{field['name'].removesuffix('[]')}={field['value']}" for field in fields}
            for card in cards.values():
                tokens = card.attrs.pop('data-catalogue-options', '').split()
                card['data-archive-options'] = ' '.join(token for token in tokens if token in exposed_tokens)
        else:
            for card in cards.values():
                card['data-archive-options'] = []
            for field in fields:
                query = urlencode({field['name']: field['value']})
                filtered = soup(fetch(source_url + '?' + query))
                for page in catalogue_pages(filtered):
                    for anchor in page.select('#sobi-archive-results .sobi-product-card a.sobi-product-card-link'):
                        key = route(anchor['href'])
                        if key in cards:
                            cards[key]['data-archive-options'].append(field['value'])
            for card in cards.values():
                card['data-archive-options'] = ' '.join(card['data-archive-options'])
        popular = soup(fetch(source_url + '?sort=popular'))
        order = 0
        for page in catalogue_pages(popular):
            for anchor in page.select('#sobi-archive-results .sobi-product-card a.sobi-product-card-link'):
                key = route(anchor['href'])
                if key in cards:
                    cards[key]['data-archive-order'] = str(order)
                    order += 1
        # The browser provides pagination and sort/view URLs for static hosting.
        for nav in main.select('#sobi-archive-results .sobi-pagination'):
            nav.decompose()

    data_file = OUT / 'assets/js/data.js'
    data = json.loads(data_file.read_text(encoding='utf-8').split(' = ', 1)[1].rstrip(';\n'))
    search = {entry['route']: entry for entry in data['search']}
    catalog = snapshots['san-pham/']
    next_pages = dict.fromkeys(link['href'] for link in catalog.select('.sobi-catalog .sobi-pagination a[href]'))
    fresh_products = {}
    for page in [catalog, *(soup(fetch(url)) for url in next_pages)]:
        for card in page.select('.sobi-catalog .sobi-product-card'):
            key = route(card.select_one('a')['href'])
            html = str(rewrite_tree(soup(str(card)), template=True))
            if route_manifest:
                sku = card.select_one('[data-sku]')
                badge = card.select_one('.sobi-product-code')
                code = (sku.get('data-sku') if sku else '') or (badge.get_text(strip=True) if badge else '')
                fresh_products[key] = {'route': key, 'title': card.select_one('h2,h3').get_text(' ', strip=True),
                                       'code': code, 'html': html,
                                       'options': card.get('data-catalogue-options', '').split()}
            else:
                for entry in data['products']:
                    if entry['route'] == key:
                        entry['html'] = html
    if route_manifest:
        data['products'] = list(fresh_products.values())
        if set(fresh_products) != products:
            raise RuntimeError(f'Catalogue listing and route manifest differ: {set(fresh_products) ^ products}')
        data.pop('catalogGroups', None)
        data['catalogueAliases'] = route_manifest['groups']
        search = {key: value for key, value in search.items() if key not in redirects}
    with ThreadPoolExecutor(max_workers=5) as pool:
        list(pool.map(lambda pair: archive_snapshot(pair[1].select_one('main'), pair[0]), snapshots.items()))

    for path, snapshot in snapshots.items():
        output, demo = exports.get(path, (OUT / path / 'index.html', None))
        if demo is None:
            demo = soup(str(exports['san-pham/'][1]))
        main = snapshot.select_one('main')
        if main is None or not main.select_one('h1'):
            raise RuntimeError(f'Missing catalogue page {path}')
        search[path] = {
            'route': path, 'title': main.select_one('h1').get_text(' ', strip=True),
            'text': main.get_text(' ', strip=True)[:25000],
        }
        stabilize_builder_ids(main, 'sobi-demo-layout')
        for tag in main.select('script, #wpadminbar, .post-edit-link, link, meta'):
            tag.decompose()
        prepare_catalogue_accordions(main)
        for anchor in main.select('.sobi-article-share a[href*="facebook.com/sharer/"]'):
            anchor['data-demo-share'] = 'facebook'
            anchor['href'] = 'https://www.facebook.com/sharer/sharer.php'
        demo.select_one('main').replace_with(rewrite_tree(main, path))
        demo.title.string = snapshot.title.get_text() + ' · Demo'
        demo.body['class'] = [*snapshot.body.get('class', []), 'sobi-static-demo']
        demo.select_one('meta[name="sobi-route"]')['content'] = path
        demo.select_one('meta[name="sobi-root"]')['content'] = relative_root(path)
        demo.select_one('link[rel="icon"]')['href'] = relative_root(path) + 'assets/theme/images/sobi-site-icon.png'
        description = snapshot.select_one('meta[name="description"]')
        demo.select_one('meta[name="description"]')['content'] = description.get('content', '') if description else ''
        # Rebuild shared chrome for new route depths, including footer and contact links.
        for selector in ('#header', '#footer'):
            node = soup(str(snapshot.select_one(selector))).find()
            demo.select_one(selector).replace_with(rewrite_tree(node, path))
        sync_quick_contacts(demo, snapshot, path)
        exports[path] = (output, demo)

    homepage = exports[''][1]
    homepage.select_one('.sobi-picks .sobi-product-grid').replace_with(
        rewrite_tree(home.select_one('.sobi-picks .sobi-product-grid'), '')
    )
    data['search'] = list(search.values())
    data_file.write_bytes(('window.SOBI_DATA = ' + json.dumps(data, ensure_ascii=False).replace('<', '\\u003c') + ';\n').encode('utf-8'))

    for path, (output, demo) in exports.items():
        existing = demo.select_one('#sobi-mega')
        if path not in snapshots and existing:
            existing.replace_with(rewrite_tree(soup(str(menu)).find(), path))
        if route_manifest and path not in snapshots and demo.select_one('#footer'):
            demo.select_one('#footer').replace_with(rewrite_tree(soup(str(home.select_one('#footer'))).find(), path))
        for form in demo.select('#header form.searchform'):
            form['action'] = rewrite_url(SITE + 'search/', path)
        for tag in demo.select('head link[rel="stylesheet"], script[src]'):
            tag.decompose()
        install_assets(demo, path)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(render_static_html(demo).encode('utf-8'))

    for path, destination in sorted(redirects.items()):
        url = rewrite_url(SITE + destination, path)
        alias = soup('<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>Trang Sobi đã chuyển</title></head><body><p><a id="catalogue-destination">Mở trang mới trên Sobi</a></p></body></html>')
        alias.select_one('a')['href'] = url
        alias.head.append(alias.new_tag('link', rel='canonical', href=url))
        script = alias.new_tag('script', src=versioned_asset(path, 'assets/js/catalogue-redirect.js'), defer='')
        alias.body.append(script)
        output = OUT / path / 'index.html'
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(render_static_html(alias).encode('utf-8'))

    manifest_file = OUT / 'docs/content-manifest.json'
    manifest = json.loads(manifest_file.read_text(encoding='utf-8'))
    manifest['generated'] = datetime.date.today().isoformat()
    manifest['pages'] = sorted(str(output.relative_to(OUT).as_posix()) for output, _ in exports.values())
    if route_manifest:
        manifest['catalogue_redirects'] = sorted(redirects)
        manifest['products'] = len(products)
        manifest['product_categories'] = len(categories)
    manifest['media_files'] = sum(asset.is_file() for asset in (OUT / 'assets/media').rglob('*'))
    manifest_file.write_bytes((json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    print(f'Synchronized {len(paths)} catalogue pages and shared navigation across {len(exports)} pages.')


def sync_quote_list():
    """Update shared quote actions, policies, forms and the dynamic product catalogue."""
    manifest_file = OUT / 'docs/content-manifest.json'
    manifest = json.loads(manifest_file.read_text(encoding='utf-8'))
    known.update(name.removesuffix('index.html') for name in manifest['pages'])
    home = soup(fetch_bytes(SITE))
    policies = {route(a['href']) for a in home.select('.sobi-footer-policies a')}
    known.update(policies)
    sources = {'': home, 'lien-he/': soup(fetch_bytes(SITE + 'lien-he/'))}
    quote_url = home.select_one('.sobi-header-quote')['href']
    for source in sources.values():
        static_quote_forms(source)
    for filename in ('quote-list.js', 'conversion.css', 'sobi.css', 'category-archive.css', 'catalog-pages.css'):
        (OUT / 'assets/theme' / filename).write_bytes(fetch_bytes(SITE + PUBLIC_THEME + filename))
    (OUT / 'assets/js/sobi.js').write_bytes(make_demo_script(fetch(SITE + PUBLIC_THEME + 'sobi.js')).encode('utf-8'))
    data_file = OUT / 'assets/js/data.js'
    data = json.loads(data_file.read_text(encoding='utf-8').split(' = ', 1)[1].rstrip(';\n'))
    products = {entry['route']: entry for entry in data['products']}
    catalogue = soup(fetch_bytes(SITE + 'san-pham/'))
    pages = dict.fromkeys(a['href'] for a in catalogue.select('.sobi-catalog .sobi-pagination a[href]'))
    card_info = {}
    for source in [catalogue, *(soup(fetch_bytes(url)) for url in pages)]:
        for card in source.select('.sobi-catalog .sobi-product-card'):
            key = route(card.select_one('.sobi-product-card-link')['href'])
            card_info[key] = str(card.select_one('.sobi-product-card-info'))
            products[key]['html'] = str(rewrite_tree(soup(str(card)), template=True))
    if set(products) != set(card_info):
        raise ValueError('Export the updated catalogue before refreshing quotes.')
    for path in sorted(policies - {'chinh-sach-bao-mat/'}):
        doc = team_page(soup(fetch_bytes(SITE + path)), path)
        stabilize_builder_ids(doc.main, prefix='sobi-policy')
        output = OUT / path / 'index.html'
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(render_static_html(doc).encode('utf-8'))
        data['search'] = [item for item in data['search'] if item['route'] != path]
        data['search'].append({'route': path, 'title': doc.main.h1.get_text(strip=True),
                               'text': doc.main.get_text(' ', strip=True)})
        name = path + 'index.html'
        if name not in manifest['pages']:
            manifest['pages'].append(name)
    data_file.write_bytes(('window.SOBI_DATA = ' + json.dumps(data, ensure_ascii=False).replace('<', '\\u003c') + ';\n').encode('utf-8'))
    for name in manifest['pages']:
        output = OUT / name
        doc = soup(output.read_text(encoding='utf-8'))
        meta = doc.select_one('meta[name="sobi-route"]')
        if not meta:
            continue
        path = meta['content']
        doc.select_one('#footer').replace_with(rewrite_tree(soup(str(home.footer)).footer, path))
        for link in doc.select('.sobi-header-quote, .sobi-quick-quote, .sobi-cta[href$="index.html#yeu-cau-bao-gia"]'):
            link['href'] = rewrite_url(quote_url, path)
        if path in sources:
            form = sources[path].select_one('.sobi-quote')
            doc.select_one('.sobi-quote').replace_with(rewrite_tree(form, path))
        if path in products:
            button = doc.select_one('.sobi-detail-copy .sobi-cta')
            action = soup(card_info[path]).select_one('[data-quote-add]')
            button['data-quote-add'] = action['data-quote-add']
            button['data-sku'] = action['data-sku']
        for card in doc.select('.sobi-product-card'):
            url = urljoin(SITE + path, card.select_one('.sobi-product-card-link')['href'])
            key = route(url.removesuffix('index.html'))
            # Keep the local image, archive filters, heading level and unique ID for this placement.
            heading = card.select_one('h2, h3')
            image = card.select_one('.sobi-product-image').extract()
            info = soup(card_info[key]).div
            title = info.select_one('h2, h3')
            title.name = heading.name
            title['id'] = heading['id']
            card.clear()
            card.append(image)
            card.append(rewrite_tree(info, path))
        for asset in doc.select('head link[rel="stylesheet"], script[src]'):
            asset.decompose()
        install_assets(doc, path)
        output.write_bytes(render_static_html(doc).encode('utf-8'))
    manifest['pages'].sort()
    manifest['generated'] = datetime.date.today().isoformat()
    manifest_file.write_bytes((json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    print(f"Refreshed {len(card_info)} models and {len(policies)} policies on {len(manifest['pages'])} pages.")


def home_side_style(source):
    """Export the public calendar with local URLs and the same midnight boundaries."""
    calendar = source.select_one('#sobi-side-data')
    if calendar:
        def local_image(url):
            if not url.startswith(SITE + 'wp-content/uploads/'):
                raise ValueError('Expected a local campaign upload.')
            return rewrite_url(url, refresh_uploads=True)
        data = json.loads(calendar.string)
        if data['default']:
            data['default'] = local_image(data['default'])
        for event in data['events']:
            event['url'] = local_image(event['url'])
        clock = 'assets/theme/side-clock.js'
        (OUT/clock).write_bytes(fetch_bytes(SITE + PUBLIC_THEME + 'side-clock.js'))
        return (f'<script id="sobi-side-data" type="application/json">{json.dumps(data)}</script>'
                f'<script defer id="sobi-side-clock" src="{versioned_asset("", clock)}"></script>')
    style = source.select_one('style#sobi-home-inline-css')
    if not style:
        return ''
    match = re.search(r'--sobi-side-art:\s*(none|url\("([^"]+)"\))\s*;', style.get_text())
    if not match:
        return ''
    value = 'none'
    if match[2]:
        url = match[2]
        if not url.startswith(SITE + 'wp-content/uploads/'):
            raise ValueError('Choose the side image from the local WordPress Media Library.')
        local = rewrite_url(url, refresh_uploads=True)
        value = f'url("{local}")'
    return (f'<style id="sobi-demo-sides">@media (min-width:1200px) {{ '
            f'body.home #content.sobi-page-content::before, body.home #content.sobi-page-content::after '
            f'{{ background-image: {value}; }} }}</style>')

def sync_banner():
    pages = json.loads((OUT/'docs/content-manifest.json').read_text(encoding='utf-8'))['pages']
    known.update(name.removesuffix('index.html') for name in pages)
    selector = '.sobi-hero-media .sobi-editorial-video'
    source = soup(fetch_bytes(SITE))
    sides = home_side_style(source)
    banner = source.select_one(selector)
    if not banner:
        raise ValueError('Select the campaign images or a video with a poster in UX Builder.')
    fragment = str(rewrite_tree(banner, '', refresh_uploads=True))
    assets = {
        'assets/theme/sobi.css': fetch_bytes(SITE + PUBLIC_THEME + 'sobi.css'),
        'assets/theme/home-audit.css': fetch_bytes(SITE + PUBLIC_THEME + 'home-audit.css'),
        'assets/theme/images/gift-collection.jpg': fetch_bytes(SITE + PUBLIC_THEME + 'images/gift-collection.jpg'),
        'assets/js/sobi.js': make_demo_script(fetch(SITE + PUBLIC_THEME + 'sobi.js')).encode('utf-8'),
    }
    for asset, content in assets.items():
        (OUT/asset).write_bytes(content)
    for name in pages:
        page = OUT/name
        html = page.read_text(encoding='utf-8')
        if name == 'index.html':
            old = soup(html).select_one(selector)
            if not old or html.count(str(old)) != 1:
                raise ValueError('Expected a single homepage campaign.')
            html = html.replace(str(old), fragment)
            html = re.sub(r'<style id="sobi-demo-sides">.*?</style>', '', html)
            html = re.sub(r'<script [^>]*id="sobi-side-(?:data|clock)"[^>]*>.*?</script>', '', html)
            html = html.replace('</head>', sides + '</head>', 1)
        for asset, content in assets.items():
            version = hashlib.sha256(content).hexdigest()[:12]
            html = re.sub(re.escape(asset) + r'\?v=[a-f0-9]+', asset + '?v=' + version, html)
        page.write_bytes(html.encode('utf-8'))
    print('Campaign synced on the homepage. Updated shared asset versions.')


def sync_order_91():
    """Use public markup only. Limit changes to these two products and their listings."""
    products = ['san-pham/bo-hop-giay-kraft-ivory-co-quai-xach-csh/', 'san-pham/lab87-tui-hop-qua-tang-co-cua-so-mica/']
    archives = ['hop-giay-mem/', 'hop-giay-mem/hop-giay/', 'tui-giay/', 'tui-giay/tui-co-cua-so/']
    paths = products + archives + ['san-pham/']
    manifest_file = OUT/'docs/content-manifest.json'
    manifest = json.loads(manifest_file.read_bytes())
    known.update(path.removesuffix('index.html') for path in manifest['pages'])
    known.update(products)
    matrices = set(products)
    if args.sync_order_2:
        products = sorted(path for path in known if path.startswith('san-pham/') and path != 'san-pham/' and (OUT/path/'index.html').is_file() and b'sobi-product-detail' in (OUT/path/'index.html').read_bytes())
        archives = [name.removesuffix('index.html') for name in manifest['pages'] if b'id="sobi-archive-results"' in (OUT/name).read_bytes()]
        paths = ['','lien-he/','chinh-sach-dat-hang/','in-theo-yeu-cau/','san-pham/'] + products + archives
        if len(products) != manifest['products'] or not archives:
            raise ValueError('Review catalogue routes before exporting.')
    with ThreadPoolExecutor(3) as pool:
        sources = dict(zip(paths, pool.map(lambda p: soup(fetch_bytes(SITE+p)), paths)))
    data_file = OUT/'assets/js/data.js'
    data = json.loads(data_file.read_text('utf8').split(' = ',1)[1].strip().rstrip(';'))
    search = {entry['route']: entry for entry in data['search']}
    catalog = sources['san-pham/']
    cards = {}
    urls = list(dict.fromkeys(a['href'] for a in catalog.select('.sobi-catalog .sobi-pagination a[href]') if '?' in a['href']))
    with ThreadPoolExecutor(3) as pool:
        for page in [catalog, *pool.map(lambda url: soup(fetch_bytes(url)), urls)]:
            for card in page.select('.sobi-catalog .sobi-product-card'):
                key = route(card.select_one('.sobi-product-card-link')['href'])
                if key in known:
                    cards[key] = card
    if set(cards) != {p['route'] for p in data['products']} | set(products):
        raise ValueError('Catalogue changed beyond the approved products. Review routes.')
    data['products'] = [{'route':key, 'title':card.select_one('h2,h3').get_text(strip=True),
        'code':card.select_one('[data-sku]').get('data-sku','') if card.select_one('[data-sku]') else '',
        'html':str(rewrite_tree(soup(str(card)),template=True)), 'options':card.get('data-catalogue-options','').split()}
        for key,card in cards.items()]
    template = OUT/'san-pham/demo-tui-kraft-day-rong-cho-do-mang-di/index.html'
    assets = ['assets/js/data.js','assets/css/base.css']
    assets.extend(['assets/js/category-archive.js','assets/js/demo.js'])
    for name in ('catalog-pages.css','conversion.css','quote-list.js','model-specs.css','model-specs.js'):
        asset = 'assets/theme/'+name
        (OUT/asset).write_bytes(fetch_bytes(SITE+PUBLIC_THEME+name).replace(b'\r\n',b'\n'))
        assets.append(asset)
    for path, source in sources.items():
        output = OUT/path/'index.html'
        doc = soup((template if path in products else output).read_bytes())
        main = source.select_one('main')
        if args.sync_order_2 and path in ('','lien-he/'):
            # Keep the reviewed static homepage (video, navigation, layout) and replace just the forms and cards.
            static_quote_forms(source)
            for existing in doc.select('.sobi-demo-form-note'):
                existing.decompose()
            for old,new in zip(doc.select('.sobi-quote-form'),source.select('.sobi-quote-form'),strict=True):
                old.insert_before(new.find_previous_sibling(class_='sobi-demo-form-note').extract())
                old.replace_with(rewrite_tree(new.extract(),path))
            lookup = {**cards, **{route(card.select_one('.sobi-product-card-link')['href']):card for card in main.select('.sobi-product-card')}}
            for old in doc.select('.sobi-product-card'):
                key = route(urljoin(SITE+path,old.select_one('.sobi-product-card-link')['href'].removesuffix('index.html')))
                if key not in lookup: raise ValueError('Unmatched card '+key)
                old.replace_with(rewrite_tree(soup(str(lookup[key])),path).select_one('.sobi-product-card'))
            html = render_static_html(doc)
            if 'sobi-packaging.test' in html or 'sobi_nonce' in html:
                raise ValueError('Unexpected local form data')
            output.write_bytes(html.encode())
            if path in search: search[path]['text'] = doc.main.get_text(' ',strip=True)[:25000]
            continue
        if path in matrices and not main.select_one('[data-sobi-models]'):
            raise ValueError('Expected a matrix on '+path)
        if path in archives:
            grid = main.select_one('#sobi-archive-results .sobi-product-grid')
            def archive_cards(page):
                return page.select('#sobi-archive-results .sobi-product-card')
            def pages(first):
                yield first
                for link in first.select('#sobi-archive-results .sobi-pagination a.page-numbers:not(.next):not(.prev)'):
                    yield soup(fetch_bytes(link['href'].split('#')[0]))
            for page in pages(main):
                if page is not main:
                    for card in archive_cards(page):
                        grid.append(card.extract())
            rank = {}
            for page in pages(soup(fetch_bytes(SITE+path+'?sort=popular'))):
                for card in archive_cards(page):
                    rank[card.select_one('.sobi-product-card-link')['href']] = len(rank)
            exposed = {f"{c['name'].removesuffix('[]')}={c['value']}" for c in main.select('.sobi-archive-options input[type=checkbox]')}
            for card in archive_cards(main):
                tokens = card.attrs.pop('data-catalogue-options','').split()
                card['data-archive-options'] = ' '.join(v for v in tokens if v in exposed)
                card['data-archive-order'] = str(rank[card.select_one('.sobi-product-card-link')['href']])
            for node in main.select('#sobi-archive-results .sobi-pagination'):
                node.decompose()
        search[path] = {'route':path, 'title':main.select_one('h1').get_text(' ',strip=True), 'text':main.get_text(' ',strip=True)[:25000]}
        stabilize_builder_ids(main, 'sobi-demo-layout')
        for tag in main.select('script, #wpadminbar, .post-edit-link, link, meta'):
            tag.decompose()
        prepare_catalogue_accordions(main)
        for link in main.select('.sobi-article-share a[href*="facebook.com/sharer/"]'):
            link['data-demo-share'] = 'facebook'
            link['href'] = 'https://www.facebook.com/sharer/sharer.php'
        doc.select_one('main').replace_with(rewrite_tree(main,path))
        doc.title.string = source.title.get_text() + ' · Demo'
        doc.body['class'] = [*source.body.get('class',[]), 'sobi-static-demo']
        doc.select_one('meta[name=sobi-route]')['content'] = path
        description = source.select_one('meta[name=description]')
        doc.select_one('meta[name=description]')['content'] = description.get('content','') if description else ''
        for tag in doc.select('head link[rel="stylesheet"], script[src]'):
            tag.decompose()
        install_assets(doc,path)
        html = render_static_html(doc)
        if 'sobi-packaging.test' in html:
            raise RuntimeError('Unexpected local link in '+path)
        output.parent.mkdir(parents=True,exist_ok=True)
        output.write_bytes(html.encode())
    data['search'] = list(search.values())
    data_file.write_bytes(('window.SOBI_DATA = '+json.dumps(data,ensure_ascii=False).replace('<','\\u003c')+';\n').encode())
    manifest['pages'] = sorted(set(manifest['pages']) | {p+'index.html' for p in products})
    manifest['products'] = len(cards)
    manifest['media_files'] = sum(p.is_file() for p in (OUT/'assets/media').rglob('*'))
    manifest['order_2' if args.sync_order_2 else 'order_91'] = paths
    manifest_file.write_bytes((json.dumps(manifest,ensure_ascii=False,indent=2)+'\n').encode())
    for asset in assets:
        version = hashlib.sha256((OUT/asset).read_bytes()).hexdigest()[:12]
        for path in manifest['pages']:
            page = OUT/path
            raw = page.read_bytes()
            updated = re.sub(re.escape(asset.encode())+rb'\?v=[a-f0-9]+', (asset+'?v='+version).encode(),raw)
            if updated != raw:
                page.write_bytes(updated)
    print('Synced',len(cards),'products and',len(paths),'routes.')


known = set()
if args.sync_order_91 or args.sync_order_2:
    sync_order_91()
    raise SystemExit(0)
if args.sync_banner:
    sync_banner()
    raise SystemExit(0)
if args.sync_quotes:
    sync_quote_list()
    raise SystemExit(0)
if args.contacts_only:
    known.update(json.loads((OUT/'docs/content-manifest.json').read_text(encoding='utf-8'))['pages'])
    known = {path.removesuffix('index.html') for path in known}
    refresh_public_contacts()
    raise SystemExit(0)
if args.sync_catalogue:
    sync_catalogue()
    raise SystemExit(0)
if args.sync_product_galleries or args.sync_product_content:
    sync_product_sections()
    raise SystemExit(0)
if args.sync_audit:
    sync_public_audit()
    raise SystemExit(0)
if args.sync_blog_editorial or args.sync_team:
    sync_editorials()
    raise SystemExit(0)
if args.sync_category_editorial:
    sync_selected_category_editorials()
    raise SystemExit(0)


pages=api('pages'); posts=api('posts'); categories=api('categories')
categories=[c for c in categories if c['slug']!='uncategorized']
seed=['san-pham/','san-pham/?trang=2']+[route(c['link']) for c in categories]
with ThreadPoolExecutor(max_workers=4) as pool:
    seed_html=dict(zip(seed,pool.map(lambda p:fetch(SITE+p),seed)))
product_cards=[]
for key in seed[:2]: product_cards+=soup(seed_html[key]).select('.sobi-product-card')
product_routes=list(dict.fromkeys(route(c.select_one('a')['href']) for c in product_cards))
base_routes=list(dict.fromkeys([route(p['link']) for p in pages]+product_routes+[route(p['link']) for p in posts]+[route(c['link']) for c in categories]))
with ThreadPoolExecutor(max_workers=5) as pool:
    documents=dict(zip(base_routes,pool.map(lambda p:fetch(SITE+p),base_routes)))
error_html=fetch(SITE+'sobi-demo-missing-page/')
documents['404.html']=error_html
known=set(base_routes)|{'search/'}
if selected_routes - known:
    raise RuntimeError('Unknown export routes: '+', '.join(sorted(selected_routes - known)))

# Sobi assets only: no Flatsome parent runtime, WordPress JS or admin files.
shutil.copytree(THEME, OUT/'assets/theme', dirs_exist_ok=True, ignore=shutil.ignore_patterns('sobi.js','.DS_Store'))
(OUT/'assets/theme/sobi.js').unlink(missing_ok=True)
shutil.copyfile(RUNTIME/'wp-content/plugins/sobi-tables/assets/tables.css',OUT/'assets/css/tables.css')
js = make_demo_script((THEME/'sobi.js').read_text(encoding='utf-8'))
(OUT/'assets/js/sobi.js').write_bytes(js.encode('utf-8'))

# Gather cards from every category, so the Blog demo remains complete even if
# the source Blog shortcode currently has an empty context on its landing page.
blog_cards=[]
for c in categories:
    for card in soup(seed_html[route(c['link'])]).select('.sobi-blog-card'):
        blog_cards.append((card,c['slug']))
post_by_route={route(p['link']):p for p in posts}
products=[]
for i,card in enumerate(product_cards):
    r=route(card.select_one('a')['href'])
    title=card.select_one('h2,h3').get_text(' ',strip=True)
    category=card.select_one('.sobi-card-category').get_text(' ',strip=True)
    group={'Túi cửa sổ':'tui-cua-so','Túi giấy kraft':'tui-giay-kraft','Túi Ivory':'tui-ivory'}.get(category,'')
    products.append({'route':r,'title':title,'code':card.select_one('[data-sku]').get('data-sku',''),'category':group,'html':str(rewrite_tree(soup(str(card)),template=True))})
blogs=[]
for card,category in blog_cards:
    anchor=card.select_one('h2 a');r=route(anchor['href']);post=post_by_route[r]
    blogs.append({'route':r,'title':anchor.get_text(' ',strip=True),'category':category,'date':post['date'],'search':soup(post['content']['rendered']).get_text(' ',strip=True),'html':str(rewrite_tree(soup(str(card)),template=True))})
blogs.sort(key=lambda p:p['date'],reverse=True)
assert len(products)==9 and len(blogs)==18,(len(products),len(blogs))
search_entries=[]
for r,raw in documents.items():
    if r=='404.html':continue
    doc=soup(raw);main=doc.select_one('main');title=main.select_one('h1') if main else None
    if title:search_entries.append({'route':r,'title':title.get_text(' ',strip=True),'text':main.get_text(' ',strip=True)[:25000]})
data={'products':products,'posts':blogs,'categories':[{'slug':c['slug'],'name':c['name'],'route':route(c['link'])} for c in categories],'search':search_entries}
if selected_routes:
    previous=json.loads((OUT/'assets/js/data.js').read_text().split(' = ',1)[1].rstrip(';\n'))
    updates={entry['route']:entry for entry in search_entries if entry['route'] in selected_routes}
    previous['search']=[updates.pop(entry['route'],entry) for entry in previous['search']]+list(updates.values())
    data=previous
(OUT/'assets/js/data.js').write_text('window.SOBI_DATA = '+json.dumps(data,ensure_ascii=False).replace('<','\\u003c')+';\n')

# An extra native static search page supports site-wide search widgets.
search_doc=soup(documents[''])
search_doc.select_one('main').clear()
search_doc.select_one('main').append(soup('<section class="sobi-shell sobi-editorial"><p class="sobi-eyebrow">KHÁM PHÁ SOBI</p><h1>Tìm kiếm nội dung</h1><form class="sobi-demo-search" role="search"><label for="demo-site-search">Từ khóa</label><div class="sobi-demo-search-row"><input id="demo-site-search" name="s" type="search" placeholder="Chất liệu, mẫu túi, bài viết..."><button class="button primary" type="submit">Tìm kiếm</button></div></form><div id="demo-site-results" aria-live="polite"></div></section>'))
search_doc.title.string='Tìm kiếm nội dung | Sobi Packaging Demo'
documents['search/']=str(search_doc)

for r,raw in documents.items():
    if selected_routes and r not in selected_routes: continue
    doc=soup(raw)
    # Keep content-level builder styles; replace the CMS head/runtime entirely.
    title=doc.title.get_text() if doc.title else 'Sobi Packaging'
    description=doc.select_one('meta[name="description"]')
    description=description.get('content','') if description else ''
    sides = home_side_style(doc) if not r else ''
    for tag in doc.find_all('script'):tag.decompose()
    head=soup('<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="robots" content="noindex,nofollow"><meta name="color-scheme" content="light"></head>').head
    title_tag=doc.new_tag('title');title_tag.string=title+' · Demo';head.append(title_tag)
    head.append(doc.new_tag('meta',attrs={'name':'description','content':description}))
    head.append(doc.new_tag('meta',attrs={'name':'sobi-root','content':relative_root(r)}))
    head.append(doc.new_tag('meta',attrs={'name':'sobi-route','content':r}))
    head.append(doc.new_tag('link',rel='icon',href=relative_root(r)+'assets/theme/images/sobi-site-icon.png'))
    if sides:
        head.extend(list(soup(sides).contents))
    if r=='404.html':
        bootstrap=doc.new_tag('script')
        bootstrap.string="const demoProject=location.pathname.split('/')[1];const demoBase=document.createElement('base');demoBase.href=new URL(['sobi-packaging','sobi-packaging-demo'].includes(demoProject)?'/'+demoProject+'/':'/',location.href).href;document.head.prepend(demoBase);"
        bootstrap.string="if(location.protocol!=='file:'){"+bootstrap.string+"}"
        head.insert(0,bootstrap)
    doc.head.replace_with(head)
    doc.html['lang']='vi'
    doc.body['class']=list(doc.body.get('class',[]))+['sobi-static-demo']
    for tag in doc.select('#wpadminbar, #main-menu, .post-edit-link, link, meta'):
        if tag.find_parent('head') is None:tag.decompose()
    # Rebuild missing Blog landing listing using public category card markup.
    if r=='blog/' and not doc.select_one('.sobi-blog-list'):
        target=doc.select_one('.sobi-blog-body .col-inner')
        listing=soup(seed_html[route(categories[0]['link'])]).select_one('.sobi-blog-list')
        target.append(listing)
    for avatar in doc.select('img.avatar'):
        avatar['src']=SITE+'wp-content/themes/sobi-flatsome/assets/images/sobi-logo.jpg'
        avatar.attrs.pop('srcset',None)
        avatar['alt']='Ảnh đại diện minh họa'
    static_quote_forms(doc)
    if r in post_by_route and not doc.select_one('#commentform'):
        article=doc.select_one('main article')
        if article:
            article.append(soup('<section class="sobi-article-comments" id="comments"><h2>Bình luận</h2><p>Chia sẻ ý kiến của bạn</p><form id="commentform" class="comment-form"><p><label for="comment">Bình luận</label><textarea id="comment" name="comment" rows="5" maxlength="3000" required></textarea></p><p><label for="author">Tên hiển thị</label><input id="author" name="author" maxlength="100" required></p><p><label for="email">Email (không hiển thị)</label><input id="email" name="email" type="email" maxlength="160" required></p><button class="button primary" type="submit">Gửi bình luận thử</button></form></section>'))
    for form in doc.select('#commentform'):
        form['data-demo-form']='comment';form['action']='#';form['method']='get'
        for hidden in form.select('input[type="hidden"]'):hidden.decompose()
        for field in form.select('[name="author"], [name="email"]'):field['required']=''
        for field in form.select('.comment-form-cookies-consent'):field.decompose()
        note=doc.new_tag('p',attrs={'class':'sobi-demo-form-note'})
        note.string='Bình luận mô phỏng, chỉ hiển thị trong phiên xem này và không được đăng lên website thật.'
        form.insert_before(note)
    for form in doc.select('form.searchform'):
        form['action']=SITE+'search/'
    for title_el in doc.select('.accordion-title'):
        title_el.name='button';title_el['type']='button';title_el.attrs.pop('href',None)
        for toggle in title_el.select('button.toggle'):toggle.name='span'
        panel=doc.find(id=title_el.get('aria-controls'))
        if panel:panel['hidden']='';panel['role']='region'
    # Order 38: the static demo no longer adds a demo banner.
    rewrite_tree(doc,r)
    prepare_article_for_demo(doc)
    install_assets(doc, r)
    noscript=doc.new_tag('noscript');noscript.string='Bật JavaScript để dùng bộ lọc, menu và form mô phỏng. Nội dung trang vẫn có thể đọc trực tiếp.';doc.body.append(noscript)
    output=OUT/('404.html' if r=='404.html' else r+'index.html')
    output.parent.mkdir(parents=True,exist_ok=True);output.write_text(str(doc))

if selected_routes:
    # Shared navigation/styles change everywhere; preserve existing editorial bodies.
    native_menu=soup(documents['']).select_one('#sobi-mega')
    for output in OUT.rglob('*.html'):
        doc=soup(output.read_text())
        route_meta=doc.select_one('meta[name="sobi-route"]')
        if route_meta is None: continue
        r=route_meta['content']
        existing_menu=doc.select_one('#sobi-mega')
        if existing_menu:
            existing_menu.replace_with(rewrite_tree(soup(str(native_menu)),r))
        for link in doc.select('link[rel="stylesheet"]'):
            path=link['href'].split('?',1)[0]
            css=(output.parent/unquote(path)).resolve()
            link['href']=path+'?v='+hashlib.sha256(css.read_bytes()).hexdigest()[:12]
        for script in doc.select('script[src]'):
            path=script['src'].split('?',1)[0]
            asset=(output.parent/unquote(path)).resolve()
            if asset.is_file(): script['src']=path+'?v='+hashlib.sha256(asset.read_bytes()).hexdigest()[:12]
        output.write_text(str(doc))

(OUT/'.nojekyll').touch()
(OUT/'robots.txt').write_text('User-agent: *\nDisallow: /\n')
manifest={'generated':'2026-11-17','source':SITE,'pages':[r+'index.html' if r!='404.html' else r for r in documents],'products':len(products),'blog_posts':len(blogs),'categories':len(categories),'media_files':len(MEDIA),'video':[{'file':str(p.relative_to(OUT)),'bytes':p.stat().st_size} for p in (OUT/'assets').rglob('*.mp4')],'source_blog_landing_rebuilt':not bool(soup(documents['blog/']).select_one('.sobi-blog-list'))}
(OUT/'docs/content-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({**manifest,'pages':len(manifest['pages'])},ensure_ascii=False,indent=2))
