"""
WW - Wanderer Wizard v1.06 - Por Rahzu
"""
#stdlib
import socket
import time
import urllib.request
import urllib.parse
import urllib.error
import queue
import sys
import os

#web dir/enumeration bruteforce de nenem em py :)

#var gofp antiga
def glyphs_of_forgotten_paths():
    """dir/file discovery"""
    
    print("\n[GLYPHS OF THE FORGOTTEN PATHS]")
    print("=" * 50)
    
    target = input("Trace seu destino (http://").strip()
    #7:colocar "or juice.shop" depois pra rodar teste igual o scan
    if not target:
        print("[!] Destino necessário")
        return
    if not target.startswith("http"):
        target = f"http://{target}"
    
    #tentar por um json como item de inventory pra carregar wordlist custom
    wordlist_path = input(f"Aperte enter para conjurar em {target}").strip()#n tinha lido a var pq esqueci de colocar f""
    
    #no termux e cmd do win n funciona
    print(f"\n[@] Desvendando {target}")
    print("[X] Ctrl+C para parar\n")
    
    #wordlist
    def build_wordlist(wordlist_file):
        words = queue.Queue()
        
        if wordlist_file and os.path.exists(wordlist_file):
            try:
                with open(wordlist_file, 'r', encoding='utf-8', errors='ignore') as f:
                    for line in f:
                        word = line.strip()
                        if word:
                            words.put(word)
                print(f"[*] {words.qsize()} palavras carregadas")
            except Exception as e:
                print(f"[!] Erro no pergaminho: {e}")
                return None
        else:
            #wordlist filtrada pelo que funciona /+add
            #1:mas tbm sendo propositalmente pequena pra evitar ruido nesse modelo
            default_words = [
                "admin", "login", "test", "backup", "config", "secret",
                "upload", "images", "css", "js", "php", "sql", "db",
                "private", "hidden", "secure", "panel", "cpanel", "wp-admin",
                "wp-content", "wp-includes", "administrator", "manager",
                "system", "api", "docs", "files", "download", "temp",
                "tmp", "log", "logs", "data", "include", "includes"
            ]
            for word in default_words:
                words.put(word)
            print("[§] Usando pergaminho comum")
        
        return words
    
    def scan_directory(word_queue, target_url, extensions=None):
        user_agent = "Mozilla/5.0"
        found = 0
        
        while not word_queue.empty():
            attempt = word_queue.get()
            attempt_list = []
            
            if "." not in attempt:
                attempt_list.append(f"/{attempt}/")
            else:
                attempt_list.append(f"/{attempt}")
            #palavra sem extensão = dir
            #palavra com "." = file
            
            if extensions:
                for ext in extensions:
                    attempt_list.append(f"/{attempt}{ext}")
            
            for path in attempt_list:
                url = f"{target_url}{urllib.parse.quote(path)}"
             
                #attempt gerando algumas urls duplicadas  
                try:
                    headers = {"User-Agent": user_agent}
                    req = urllib.request.Request(url, headers=headers)
                    #user-agent definido (evita block basico)
                    response = urllib.request.urlopen(req, timeout=5)
          #timeout em 5 agora pra n travar
                   
                    if len(response.read()):
                        print(f"[+] {response.code} -> {url}")
                        found += 1
                
#n diferencia padrao de valido /sem comparacao de baseline
              
                               
#ignorar 404  
                except urllib.error.HTTPError as e:
                    if e.code != 404:
                        print(f"[!] {e.code} -> {url}")
                except:
                    pass
        
        return found
#mostrar o resto
    word_queue = build_wordlist(wordlist_path if wordlist_path else None)
    if not word_queue:
        return
    
    
    extensions = [".php", ".html", ".txt", ".bak", ".orig", ".inc"]#add(?)
    
    try:
        found = scan_directory(word_queue, target, extensions)
        print(f"\n[*] Feito: {found} caminhos encontrados")
#found conta qualquer resposta com body /nao necessariamente valida
    except KeyboardInterrupt:
        print("\n[*] Suspenso")
    except Exception as e:
        print(f"[!] Erro: {e}")

#thousand knocking hands ou mil mões que batem a valer /tentativa n 7420 de port scanner

#var thkh antiga
def thousand_knocking_hands():
    """scanner de porta tcp"""
    
    print("\n[THOUSAND KNOCKING HANDS]")
    print("=" * 50)
    
    target = input("Aponte onde estão as portas que desejas bater:").strip() or "scanme.nmap.org" #url e portas padrao automatico se input for invalido /vazio - executa teste de qualquer jeito agora
    start_port = int(input("Primeira porta:").strip() or "1") 
    end_port = int(input("Última porta:").strip() or "100")
    #bem melhor depois de tirar try/except
    
    if end_port < start_port:
        print("[!] A última deve ser maior que a primeira")
        return
    
    print(f"\n[*] Knocking {target}:{start_port}-{end_port}")
    print("[*] Ctrl+C pra parar\n")
    
#portscanner
    def check_port(host, port):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        #tcp syn completo
        #timeout mais curto
        
        try:
            result = sock.connect_ex((host, port))
            sock.close()
            return result == 0
            #0 = conectado
        except:
            sock.close()
            return False
    
    open_ports = []
    total = end_port - start_port + 1
    #scan tcp (nao syn scan)
    #mais lento, mais detectavel
    try:
        for port in range(start_port, end_port + 1):
            if check_port(target, port):
                print(f"[+] {port} ABERTO")
                open_ports.append(port)
            else:
                progress = ((port - start_port) / total) * 100
                print(f"Knocking... {progress:.1f}%", end='\r')
                #barrinha de progresso em % ao inves da listagem ficou melhor /mais limpo
    #scan fica lento com ranges grandes (!)
    except KeyboardInterrupt:
        print("\n\n[*] Interrompido")
    
    except Exception as e:
        print(f"\n[!] Erro: {e}")
    
    print(f"\n[§] Knocked: {len(open_ports)} portas abertas")
    if open_ports:
        print(f"[°] Portas: {open_ports}")
#propositalmente ruim para fins didaticos
#single-threaded pra clareza e predict

#============================================ MENU

def show_banner():
    print("""
    ╔══════════════════════════════╗
    ║           WANDERER WIZARD          ║
    ║        Prediction Mage Spells      ║
    ╚══════════════════════════════╝\n            Developed by Rahzu © 2025
    """) #essa parte direita do banner n arruma nem a pau / contratar front end


#aplicacao pratica de arq extensivel / melhor pra add novos 'spells' futuramente
#baseada em dispatcher de funcoes
def main():
    spells = {
        "1": {
            "name": "Glyphs of the Forgotten Paths",
            "desc": "...para descobrir caminhos ocultos\n",
            "func": glyphs_of_forgotten_paths
        },#att vars
        "2": {
            "name": "Thousand Knocking Hands",
            "desc": "...para descobrir quais portas estão abertas\n",
            "func": thousand_knocking_hands
        },
        "0": {
            "name": "Sair",
            "desc": "...para seguir seu rumo\n",
            "func": lambda: sys.exit(0)
        }
    }
#loop principal
    while True:
        show_banner()
        
        print("SPELLS:")
        print("-" * 50)#agora ficou bonito
        for key, spell in spells.items():
            print(f"[{key}] {spell['name']}")
            print(f"    {spell['desc']}")
        print("-" * 50)#mas podia centralizar depois (?)
        
        choice = input("\nCast spell: ").strip()
        
        if choice in spells:
            if choice == "0":
                spells[choice]["func"]()
                break #exit
            
            print()
            spells[choice]["func"]()
            input("\nEnter para voltar...")
        
        else:
            print("\n[!] Spell não aprendida\n Escolha uma conjurável\n")
            time.sleep(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[*] Encerrado")
        #pra n quebrar mais terminal
    except Exception as e:
        print(f"\n[!] Erro: {e}")