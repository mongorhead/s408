import os
import re
import unicodedata

# Pasta com os ficheiros .md
BASE = os.getcwd()  # ou substitui pelo caminho completo

# Lista com a tua ordem personalizada
custom_order = [
"Paleolítico",
"Neolítico",
"Arte Mesopotâmica",
"Arte Egípcia",
"Arte Grega",
"Arte Romana",
"Arte Cristã Primitiva",
"Arte Bizantina",
"Arte Islâmica",
"Românico",
"Gótico",
"Renascimento e Barroco",
"Proto-Renascimento",
"Renascimento",
"Maneirismo",
"Barroco",
"Rococó",
"Neoclassicismo",
"Academicismo",
"Romantismo",
"Orientalismo",
"Realismo",
"Pré-Rafaelismo",
"Macchiaioli",
"Arts & Crafts",
"Modernismo",
"Impressionismo",
"Esteticismo",
"Pós-Impressionismo",
"Simbolismo",
"Art Nouveau",
"Expressionismo",
"Secessão Vienense",
"Foto-Secessão",
"Fauvismo",
"Die Brücke",
"Vanguardas",
"Cubismo",
"Futurismo",
"Arte Abstrata",
"Arte Metafísica",
"Orfismo",
"Art Déco",
"Der Blaue Reiter",
"Cubo-Futurismo",
"Rayonismo",
"Sincronismo",
"Vorticismo",
"Suprematismo",
"Precisionismo",
"Dadaísmo",
"Formism",
"De Stijl - Neoplasticismo",
"Purismo",
"Bauhaus",
"Nova Objetividade",
"New Vision",
"Constructivismo",
"Abstração Geométrica",
"International Style",
"Realismo Social",
"Muralismo",
"Modernismo Brasileiro",
"Harlem Renaissance",
"Surrealismo",
"Arte Concreta",
"American Documentary Photography",
"Realismo Socialista",
"Black Mountain College",
"Universalismo Construtivo",
"Abstração Lírica",
"Expressionismo Abstrato",
"Arte Bruta",
"Concretismo",
"Realismo-Fantástico",
"Lettrism",
"Spazialismo",
"CoBrA",
"Action Painting",
"Art Informel",
"Tachisme",
"Color Field Painting",
"Neo-Dada",
"Gutai",
"Hard Edge Painting",
"Pop Art",
"Kinetic Art",
"Internacional Situacionista",
"Neo-Concretismo",
"Happening",
"Fluxus",
"Accionismo Vienense",
"Nouveau Réalisme",
"Minimalism",
"Performance Art",
"Sound Art",
"Graffiti Art",
"Cybernetic Robotic Art",
"Environment Art",
"Video Art",
"Capitalist Realism",
"Op Art",
"Conceptual Art",
"Body Art",
"Black Arts Movement",
"Site-Specific Art",
"Post-Minimalism",
"Process Art",
"Mail Art - Correspondence Art - Postal Art",
"Land Art",
"Arte Povera",
"Institutional Critique",
"Feminist Art",
"Photorealism - Hyperrealism - Superrealism",
"Installation Art",
"Pós-Modernismo",
"Tansaekhwa - Dansaekhwa",
"Nsukka Group",
"Papunya Tula",
"Fotografia Contemporânea",
"Düsseldorf School of Photography",
"Resistance Art",
"Afrofuturismo",
"Bad Painting",
"Pictures Generation",
"New Topographics",
"Neo-Expressionismo",
"Transvanguarda",
"Simulationism",
"Appropriation Art",
"Neoism",
"New British Sculpture",
"Arte Pós-Colonial",
"British Black Arts Movement",
"Abject Art",
"Vancouver School of Photo-conceptualism",
"Neo-Geo",
"Young British Artists",
"Arte Relacional",
"Archival Art",
"Tactical Media",
"Xiamen Dada",
"Cynical Realism",
"Arte Digital",
"New Media Art",
"Bio Art",
"Ecofeminist Art",
"Net Art",
"Superflat",
"Pós-Pós-Modernismo",
"Estéticas Decoloniais",
"Post-Digital Art",
"Post Internet Art",
"Arte Ambiental",
"Social Practice Art",
"Data Art",
"Realismo-Especulativo",
"Altermodernismo",
"Platform Art",
"Metamodernismo",
"Zombie Formalism",
"NFT Art",
"AI Art"
]


# Criar mapping: título → número da ordem
order_map = {name: str(i+1) for i, name in enumerate(custom_order)}

# Função de normalização NFC (resolve acentos e caracteres combinados)
def normalize(name):
    return unicodedata.normalize('NFC', name)

# Loop pelos ficheiros
for fname in os.listdir(BASE):
    if not fname.endswith(".md"):
        continue

    name_no_ext = fname.replace(".md","")
    norm_name = normalize(name_no_ext)

    # Encontrar título correspondente na lista, usando normalização
    found = False
    for title in order_map.keys():
        if normalize(title) == norm_name:
            order_value = order_map[title]
            found = True
            break

    if not found:
        print(f"⚠ Ignorado (não na lista): {fname}")
        continue

    path = os.path.join(BASE, fname)
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # Separar frontmatter
    parts = content.split('---', 2)
    if len(parts) < 3:
        print(f"⚠ Sem frontmatter: {fname}")
        continue

    start, yaml, rest = parts[0], parts[1], parts[2]

    # Substituir ou adicionar order
    if re.search(r'^\s*order\s*:', yaml, flags=re.MULTILINE):
        # ✅ fix para evitar erro de grupo com números
        yaml_fixed = re.sub(r'^(\s*order\s*:\s*).*$', fr'\g<1>{order_value}', yaml, flags=re.MULTILINE)
    else:
        # adiciona logo abaixo da linha type:
        yaml_fixed = re.sub(r'^(.*type\s*:\s*.*)$', r"\1\norder: "+order_value, yaml, flags=re.MULTILINE)

    new_content = '---' + yaml_fixed + '---' + rest

    if new_content != content:
        with open(path, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("✔ Atualizado:", fname)

print("\nDONE")
