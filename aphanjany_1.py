import random
import time
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Umdlalo Wamagama esiZulu", page_icon="🔎", layout="centered")

# Amagama ayimfihlo athathwe ohlwini olunikeziwe.
AMAGAMA = [
    "dinsi", "ubude", "ala", "bhuqe", "inja", "vuka", "azi", "ubaba", "bala", "beka",
    "cela", "uju", "dala", "dela", "duma", "fana", "fika", "gula", "hamba", "hlela",
    "lala", "ucu", "lima", "loba", "lula", "eluka", "qhina", "misa", "inono", "neka",
    "unina", "noma", "nuka", "phaka", "phela", "phika", "qala", "qeda", "qina", "sala",
    "suza", "siza", "suka", "shipha", "vela", "vula", "wena", "yena", "woza", "zala",
    "amanzi", "amanga", "amandla", "amasimu", "amashumi", "isandla", "isango", "isikole",
    "isinkwa", "isitulo", "ithanga", "izandla", "izinkomo", "umfundi", "ubisi", "uboya",
    "ukudla", "ukufa", "ukufika", "ukulala", "ukuma", "ukubona", "ukubhala", "ukuhamba",
    "ukufunda", "ukusebenza", "inxele", "umfana", "umfula", "umgodi", "umhlaba", "umoya",
    "umuntu", "umuthi", "umuzi", "uzalo", "inyoni", "imali", "indoda", "ingane", "indlu",
    "izulu", "ilanga", "inyanga", "izinkuni", "umngane", "umndeni", "umsebenzi", "ukudlala",
    "ukucula", "ukusiza", "ukubuza", "ukuphila", "uthando", "iqabunga", "ukuphuza", "ukuthenga",
    "ukuthengisa", "ubuchopho", "ukuvuka", "umkhuhlane", "ukugeza", "ukupheka", "ukushanela",
    "ukubala", "ukufundisa", "ukukhuluma", "ukulalela", "ukucabanga", "ilifu", "ukukhohlwa",
    "emmome", "ukuvala", "ukubamba", "ukulahla", "umhlahlandlela", "ukufuna", "ukuthanda",
    "ukwesaba", "ukujabula", "ukukhala", "mamatheka", "ukugijima", "ukuhleka", "amathe",
    "ukudansa", "ukudweba", "immbila", "abafundi", "uluntu", "abazali", "isizwe", "izibazi",
    "amakhaya", "amakhanda", "amakhasi", "amakhono", "intuthwane", "amapensela", "amafasitela",
    "amapulazi", "amabhodlela", "isibhakabhaka", "abantwana", "izikole", "izincwadi", "izihlalo",
    "izicathulo", "izimbali", "izinkanyezi", "izintaba", "izihlahla", "izilwane", "izinyawo",
    "izinkinga", "izimpendulo", "izifundo", "izindaba", "izithombe", "emkhathini", "izindlela",
    "izethulo", "izithelo", "isibindi", "izinsuku", "izinyanga", "izimpahla", "izibuko", "isigidi",
    "ikhulu", "inkulungwane", "shumayela", "shayela", "umshayeli", "umculi", "umlimi", "umakhi",
    "umthengisi", "umakhelwane", "umzali", "umntwana", "umkhumbi", "umgwaqo", "shanyela", "umdlalo",
    "umculo", "umlando", "cabanga", "umthetho", "umhlangano", "umkhosi", "gcagcelwa", "umzimba",
    "umlenze", "umunwe", "umkhono", "umhlane", "ikhanda", "ikhaya", "bhodla", "ihhashi", "ihubo",
    "inqola", "ihhovisi", "emlilweni", "isikhathi", "yenda", "isithelo", "isihluthulelo", "isibonelo",
    "isigubhu", "isivumelwano", "isiketi", "isikhwama", "isibhedlela", "ukwetshisa", "isitimela",
    "izikhukhula", "isikhova", "isiphuzo", "isidlo", "isixazululo", "ukuphumelela", "ukubambisana",
    "ukuzimisela", "ukuzivocavoca", "ukuxoxisana", "uzamcolo", "ukulungisa", "ukuhlela", "inkululeko",
    "umthandazo", "ukuthuthuka", "ukuziphatha", "ukuzilolonga", "ukuzibophezela", "bingelela", "ukubonga",
    "ukuxolisa", "ukuphendula", "ukuchaza", "ukubonisa", "ukuhlola", "fundisa", "cwayiza", "ukwakha",
    "umkhondo", "ukuguqula", "ukuhlanganisa", "ukuhlukanisa", "ukulinganisa", "imikhonto", "ukubhukuda",
    "ukukhwela", "ukushayela", "ukuthunga", "amadolo", "ubungane", "ubumnandi", "hlakanipha", "ubuhle",
    "ububele", "ubuqotho", "ubuthongo", "ubuhlungu", "ubungcweti", "ubulungiswa", "inhliziyo", "ubumnene",
    "ubumqoka", "ubunzima", "ubukhulu", "ubuningi", "umkhomazi", "ububanzi", "ubunono", "umlotha",
    "ukuzithoba", "imisebe", "ukuzimela", "emathunjini", "ukubekezela", "umgede", "isiziba", "juluka",
    "ukuzilungiselela", "inhlabathi", "ukuziphendulela", "ukuhlakanipha", "ukukhuthazeka", "thumba",
    "ntshontshwa", "umkhulungwane", "ukuxhumana", "ukuxazulula", "ukuhlalisana", "ukuhlukumezeka",
    "ezombusazwe", "ukucabangisisa", "ukuzindla", "ezokuthutha", "umengameli", "umshumayeli", "ukuhleleka",
    "ukulungiselela", "minya", "minza", "ukubabuthakathaka", "isehlukaniso", "indandatho", "isicoco",
    "indondo", "isihluthu", "intshebe", "phaphatha", "ukuthakazelelana", "qhwanda", "ukwazisana",
    "izingqungqulu", "impatha", "iziko", "ukuthandana", "ukuthandeka", "ukuthandazela", "intombazane",
    "kitazeka", "imizwilili", "igidangoma", "isifundiswa", "xilongeka", "izipopolo", "ezimbonini",
    "izithandani", "ukwenziwa", "umabhalane", "incwadi", "ichweba", "emhosheni", "ukuhlwa", "ikwindla",
    "ihlobo", "imvuselelo", "intwasahlobo", "emndenini", "ukusizana", "umkhomo", "ukubuyisana", "ukubuyekeza",
    "isikhungo", "ukuphakamisana", "umkhakha", "ukwehlukanisa", "ukwehluleka", "ukuphazamiseka",
    "ukuphazamisana", "isikhukhukazi", "ukufuya", "ukuzikhumbuza", "ukuzifundisa", "izinwele", "ukuzilawula",
    "ilala", "inkonkoni", "ubucwebe", "ukuzibandakanya", "intshontsho", "izihlabathi", "emsamo", "izitshalo",
    "ubhontshisi", "lulama", "ubhejane", "uchungechunge", "uxhaxha", "utshwala", "ukuthwala", "indlondlo",
    "isiqhwaga", "isibhakela", "itshitshi", "indlulamithi", "amanxusa", "umdlavuza", "umthombo", "isiphongo",
    "ihwanqa", "izelamani", "impumalanga", "cathula", "amalahle", "ndindizela", "didizela",
]

_grid = components.declare_component("zulu_drag_grid", path=str(Path(__file__).parent / "grid_component"))

st.markdown("""<style>
[data-testid="stAppViewContainer"] {background:linear-gradient(135deg,#fff9e8,#effaf5);}
.help{text-align:center;color:#375e4f;font-size:.95rem;}
</style>""", unsafe_allow_html=True)

def khetha_igama(ubude):
    amagama = list(dict.fromkeys(AMAGAMA))
    afanayo = [w for w in amagama if len(w) == ubude]
    amade = [w for w in amagama if len(w) > ubude]
    return random.choice(afanayo or amade or amagama)

def qala_umjikelezo(ubude):
    igama = khetha_igama(ubude)
    n = min(15, max(9, len(igama) + 2))
    igridi = [[random.choice("abcdefghijklmnoprstuvwxyz") for _ in range(n)] for _ in range(n)]
    directions = [(0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)]
    spots = [(r,c,dr,dc) for dr,dc in directions for r in range(n) for c in range(n)
             if 0 <= r+dr*(len(igama)-1) < n and 0 <= c+dc*(len(igama)-1) < n]
    r,c,dr,dc = random.choice(spots)
    for i,ch in enumerate(igama): igridi[r+dr*i][c+dc*i] = ch
    st.session_state.igridi, st.session_state.imfihlo = igridi, igama
    st.session_state.isimo = "dlala"
    st.session_state.umkhawulo = time.time() + st.session_state.isikhathi_esisele
    st.session_state.umjikelezo = st.session_state.get("umjikelezo", 0) + 1

if "isimo" not in st.session_state:
    st.session_state.isikhathi_esisele = 60
    st.session_state.ubude = 3
    st.session_state.amaphuzu = 0
    st.session_state.umjikelezo = 0
    qala_umjikelezo(3)

st.title("🔬 Uhlelo Lomdlalo Wezinhlamvu Zamagama esiZulu")
st.markdown("### Uhlelo Lokufunda Ngokwakheka Kwamagama esiZulu")
st.markdown("---")
st.markdown("<p class='help'>Thola igama elifihliwe. Lingahamba liqonde noma litsheke, liye kunoma yiluphi uhlangothi.</p>", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### 👥 Umsunguli wohlelo")
    st.info("**Lolu hlelo lusungulwe ngu:**\n\n🎓 **Mthuli Buthelezi**\n\n🎓 **Isikhungo Sezobuchwepheshe Boluntu™**\n\n**ubuchwephesheboluntu@gmail.com**")
    st.markdown("---")
    st.markdown("### ⏱️ Isikhathi nomdlalo")
    st.write("Umdlalo uqala ngamagama amafushane, bese amagama aba made njengoba uthola amaphuzu.")
    if st.button("Qala kabusha", use_container_width=True):
        st.session_state.amaphuzu = 0
        st.session_state.ubude = 3
        st.session_state.isikhathi_esisele = 60
        qala_umjikelezo(3)
        st.rerun()

try:
    from streamlit_autorefresh import st_autorefresh
    st_autorefresh(interval=1000, key="iwashi")
except ImportError:
    pass

if st.session_state.isimo == "dlala":
    okusele = max(0, int(st.session_state.umkhawulo-time.time()+0.999))
    st.metric("⏳ Isikhathi", f"{okusele} s")
    st.caption(f"Amaphuzu: {st.session_state.amaphuzu}")
    st.markdown("<p class='help'>Hudula igundane noma umunwe phezu kwezinhlamvu zegama.</p>", unsafe_allow_html=True)
    ukukhetha = _grid(grid=st.session_state.igridi, key=f"igridi_{st.session_state.umjikelezo}", default=[])
    if ukukhetha:
        indices = [int(x) for x in ukukhetha]
        n = len(st.session_state.igridi)
        r0,c0 = divmod(indices[0],n); r1,c1 = divmod(indices[-1],n)
        dr,dc = (r1>r0)-(r1<r0),(c1>c0)-(c1<c0)
        umugqa_oqondile = dr == 0 or dc == 0 or abs(r1-r0) == abs(c1-c0)
        igama = ""
        if umugqa_oqondile:
            ubude = max(abs(r1-r0),abs(c1-c0))+1
            igama = "".join(st.session_state.igridi[r0+dr*i][c0+dc*i] for i in range(ubude))
        if igama == st.session_state.imfihlo or igama[::-1] == st.session_state.imfihlo:
            st.session_state.amaphuzu += 1
            st.session_state.ubude = min(18, max(st.session_state.ubude+1, len(st.session_state.imfihlo)+1))
            st.session_state.isikhathi_esisele = max(0, st.session_state.umkhawulo-time.time()) + 25
            st.session_state.isimo = "win"
        else:
            st.session_state.umjikelezo += 1
        st.rerun()
    if okusele <= 0:
        st.session_state.isimo = "hluliwe"
        st.rerun()
elif st.session_state.isimo == "win":
    st.balloons()
    st.success("🎉 Halala, Unqobile, Dlala futhi 🎉")
    st.info(f"Isikhathi sakho sengeziwe ngemizuzwana engu-25. Amaphuzu: {st.session_state.amaphuzu}")
    if st.button("Dlala futhi", type="primary", use_container_width=True):
        qala_umjikelezo(st.session_state.ubude)
        st.rerun()
else:
    st.error(f"Nxese. Ngeshobolo wehlulekile. Kepha ungadlala futhi. Igama obekufanele ulithole: **{st.session_state.imfihlo.upper()}**")
    if st.button("Dlala futhi", type="primary", use_container_width=True):
        st.session_state.isikhathi_esisele = 60
        qala_umjikelezo(st.session_state.ubude)
        st.rerun()

