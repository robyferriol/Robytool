import socket
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor

VERDE = "\033[92m"
ROSSO = "\033[91m"
AZZURRO = "\033[96m"
RESET = "\033[0m"

def banner():
    print(AZZURRO + r"""
  ____   ___  ______   __
 |  _ \ / _ \| __ ) \ / /
 | |_) | | | |  _ \\ V /
 |  _ <| |_| | |_) || |
 |_| \_\\___/|____/ |_|
      T O O L   v1.4
    """ + RESET)

def radar():
    sito = input("Che sito vuoi controllare? ")
    try:
        ip = socket.gethostbyname(sito)
        socket.create_connection((sito, 80), timeout=3)
        print(VERDE + sito + " e' ONLINE - IP: " + ip + RESET)
    except:
        print(ROSSO + sito + " e' OFFLINE" + RESET)

def mini_sherlock():
    username = input("Che username vuoi cercare? ")
    siti = {
        "Git"+"Hub": "https://github.com/" + username,
        "Tw"+"itch": "https://www.twitch.tv/" + username,
        "You"+"Tube": "https://www.youtube.com/@" + username,
    }
    for nome, url in siti.items():
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            urllib.request.urlopen(req, timeout=5)
            print(VERDE + "[+] " + nome + ": TROVATO -> " + url + RESET)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                print(ROSSO + "[-] " + nome + ": non trovato" + RESET)
            else:
                print("[?] " + nome + ": bloccato " + str(e.code))
        except:
            print("[?] " + nome + ": errore di rete")

def dorks():
    username = input("Che username vuoi cercare? ")
    lista = [
        '"' + username + '"',
        '"@' + username + '"',
        "inurl:" + username,
        "site:instagram.com " + username,
        "site:tiktok.com " + username,
        '"' + username + '" filetype:pdf',
    ]
    for d in lista:
        print(AZZURRO + d + RESET)

def porte():
    sito = input("Che sito vuoi controllare? ")
    try:
        ip = socket.gethostbyname(sito)
    except:
        print(ROSSO + "Sito non trovato" + RESET)
        return
    print("IP di " + sito + ": " + ip)
    for porta in [80, 443, 22, 21, 25, 53]:
        try:
            s = socket.create_connection((sito, porta), timeout=2)
            print(VERDE + "Porta " + str(porta) + " APERTA" + RESET)
            s.close()
        except:
            print(ROSSO + "Porta " + str(porta) + " chiusa" + RESET)

def mio_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip_locale = s.getsockname()[0]
    except:
        ip_locale = "non trovato"
    s.close()
    try:
        ip_pubblico = urllib.request.urlopen("https://api.ipify.org", timeout=5).read().decode()
    except:
        ip_pubblico = "non trovato"
    print(AZZURRO + "IP locale (casa tua): " + ip_locale + RESET)
    print(VERDE + "IP pubblico (internet): " + ip_pubblico + RESET)

def rete():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        mio = s.getsockname()[0]
    except:
        print(ROSSO + "Non sei su un WiFi" + RESET)
        return
    s.close()
    base = ".".join(mio.split(".")[:3]) + "."
    print("Il tuo IP: " + mio)
    print("Scansiono " + base + "1-254 ...")
    def controlla(numero):
        ip = base + str(numero)
        for porta in [80, 443, 53, 22, 8008, 8080]:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.4)
            risultato = sock.connect_ex((ip, porta))
            sock.close()
            if risultato == 0 or risultato == 111:
                return ip
        return None
    trovati = []
    with ThreadPoolExecutor(max_workers=50) as pool:
        for ip in pool.map(controlla, range(1, 255)):
            if ip:
                trovati.append(ip)
    print(VERDE + "Dispositivi trovati: " + str(len(trovati)) + RESET)
    for ip in trovati:
        if ip == mio:
            print(ip + "  <- TU")
        elif ip == base + "1":
            print(ip + "  <- probabilmente il ROUTER")
        else:
            print(ip)

def info_sito():
    sito = input("Che sito vuoi controllare? ")
    try:
        ip = socket.gethostbyname(sito)
        print("IP: " + ip)
    except:
        print(ROSSO + "Sito non trovato" + RESET)
        return
    try:
        print("Nome inverso: " + socket.gethostbyaddr(ip)[0])
    except:
        print("Nome inverso: nessuno")
    try:
        req = urllib.request.Request("https://" + sito, headers={"User-Agent": "Mozilla/5.0"})
        r = urllib.request.urlopen(req, timeout=5)
        print(VERDE + "Codice risposta: " + str(r.status) + RESET)
        print("Server: " + str(r.headers.get("Server")))
        print("Tipo contenuto: " + str(r.headers.get("Content-Type")))
    except Exception as e:
        print(ROSSO + "Errore HTTP: " + str(e) + RESET)


banner()

while True:
    print(AZZURRO + "\n=== MENU ===" + RESET)
    print("1. Radar sito")
    print("2. Mini-Sherlock username")
    print("3. Dorks Google")
    print("4. Controllo porte")
    print("5. Mio IP")
    print("6. Dispositivi sul mio WiFi")
    print("7. Info sito")
    print("8. Esci")
    scelta = input("Scegli: ")
    if scelta == "1":
        radar()
    elif scelta == "2":
        mini_sherlock()
    elif scelta == "3":
        dorks()
    elif scelta == "4":
        porte()
    elif scelta == "5":
        mio_ip()
    elif scelta == "6":
        rete()
    elif scelta == "7":
        info_sito()
    elif scelta == "8":
        print("Chiuso.")
        break
    else:
        print(ROSSO + "Scelta non valida" + RESET)
