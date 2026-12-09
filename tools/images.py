"""Gera as imagens otimizadas do site a partir das fontes (prints, gráficos, badges)."""
import sys, os
from PIL import Image

OUT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'img')
CH = '/home/user/charts'
SH = '/home/user/shots'
LL = '/home/user/wekoda/learning-lab/design/screenshots'
RF = '/mnt/project-files/paulo-portfolio/refs'

def save(src, dst, width, crop=None, q=82):
    im = Image.open(src).convert('RGB')
    if crop:
        im = im.crop(crop)
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    p = os.path.join(OUT, dst)
    im.save(p, 'WEBP', quality=q, method=6)
    print(dst, im.size, os.path.getsize(p) // 1024, 'KB')

# Projetos web e app (prints 1440x900)
for name in ['isabella-home', 'isabella-sobre', 'poiema-home', 'poiema-loja']:
    save(f'{SH}/{name}.png', f'projetos/{name}.webp', 1440)
for name in ['isabella-mobile', 'poiema-mobile']:
    save(f'{SH}/{name}.png', f'projetos/{name}.webp', 390)
save(f'{LL}/painel-1440-light.png', 'projetos/lab-painel.webp', 1440, crop=(0, 0, 1440, 900))
save(f'{LL}/fisica-1440-dark.png', 'projetos/lab-fisica.webp', 1440, crop=(0, 0, 1440, 900))

# Gráficos reais dos notebooks (um por projeto)
charts = {
    'tsunami': 'Semantix-EarthquakeTsunami-prediction__05.png',
    'tsunami-violino': 'Semantix-EarthquakeTsunami-prediction__01.png',
    'fraude': 'bank-43-__01.png',
    'hospitalar': 'Projeto-hospitalar__02.png',
    'marketing': 'marketing-campaign__01.png',
    'credito-arvore': 'Tree-decision__01.png',
    'credito-nb': 'Credit-score-Naive-Bayes__01.png',
    'mall': 'Clustering-mall__02.png',
    'pinguins': 'Clustering-Penguins__01.png',
    'vinho': 'wine-quality-project__02.png',
    'aluguel': 'avanced-regression__02.png',
    'imoveis': 'regressao-simples-e-multipla__03.png',
    'hipotese': 'Teste_unilateral__01.png',
    'churn': 'Analise_bivariada__02.png',
    'churn-pais': 'taxa_churn__05.png',
    'pre-modelagem': 'Profissao-Cientista-de-Dados-M17-Projeto__04.png',
    'pbi-games': 'dashboard_games.png',
    'pbi-vendas': 'dashboard_vendas.png',
}
charts_extra = {'eda': '/home/user/charts2/ex-ciencia-de-dados-2__01.png'}
for k, f in charts.items():
    save(f'{CH}/{f}', f'graficos/{k}.webp', 1100)
for k, f in charts_extra.items():
    save(f, f'graficos/{k}.webp', 1100)
# print deste próprio site (gerado com Playwright)
if os.path.exists(f'{SH}/h-0.png'):
    save(f'{SH}/h-0.png', 'projetos/portfolio.webp', 1440)

# Badges e certificados
save(f'{RF}/badge-databricks-aibi-hd.png', 'badges/databricks-aibi.webp', 640)
save(f'{RF}/badge-databricks-fundamentals-hd.png', 'badges/databricks-fundamentals.webp', 640)
save(f'{RF}/cert-ebac-cientista-dados.png', 'badges/ebac-certificado.webp', 1100)
save(f'{RF}/cert-databricks-get-started.png', 'badges/databricks-get-started.webp', 1100)

# Badges com fundo transparente (remove o branco ligado às bordas)
from PIL import ImageDraw
def cutout(src, dst, width):
    im = Image.open(src).convert('RGBA')
    w, h = im.size
    for seed in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0), (w // 2, h - 1)]:
        if sum(im.getpixel(seed)[:3]) > 600:
            ImageDraw.floodfill(im, seed, (0, 0, 0, 0), thresh=60)
    im = im.crop(im.getbbox())
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    p = os.path.join(OUT, dst)
    im.save(p, 'WEBP', quality=88, method=6)
    print(dst, im.size)
cutout(f'{RF}/badge-databricks-aibi-hd.png', 'badges/databricks-aibi.webp', 560)
cutout(f'{RF}/badge-databricks-fundamentals-hd.png', 'badges/databricks-fundamentals.webp', 560)
