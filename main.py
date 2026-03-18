import cloudscraper
import time
import os

# --- CONFIGURAÇÕES ---
# No Render, você pode colocar os tokens direto no código ou em 'Environment Variables'
BOT_TOKEN = "8268267602:AAFGVYOpsWQ3RfTrJqMAnumOx_cVzCCe5ZU"
CHAT_ID = "8540213444"

scraper = cloudscraper.create_scraper()
alertados = set()

def enviar_msg(texto):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    try:
        scraper.post(url, json={'chat_id': CHAT_ID, 'text': texto, 'parse_mode': 'Markdown'}, timeout=10)
    except:
        pass

def monitor():
    enviar_msg("🔓 *ROBÔ LIBERTADO!* \nRodando sem limites e sem bloqueios.")
    
    while True:
        try:
            # Esta URL funciona perfeitamente fora do PythonAnywhere
            res = scraper.get("https://futebol-liberado-api.vercel.app/api/livescore", timeout=20).json()
            
            for jogo in res.get('matches', []):
                minuto = int(jogo.get('minute', 0))
                placar = jogo.get('score', "0-0")
                fid = jogo.get('id')
                
                if placar == "0-0":
                    # Suas Janelas de Ouro
                    if (28 <= minuto <= 31) or (73 <= minuto <= 76):
                        if fid not in alertados:
                            cantos = int(jogo.get('corners', 0) or 0)
                            atq_p = int(jogo.get('dangerous_attacks', 0) or 0)
                            chutes = int(jogo.get('total_shots', 0) or 0)
                            xg = float(jogo.get('xg', 0.0) or 0.0)

                            # Lógica OU: Se bater qualquer um, avisa!
                            if cantos >= 1 or atq_p >= 25 or chutes >= 6 or xg >= 1.0:
                                msg = (f"🔥 *OPORTUNIDADE* (0x0)\n"
                                       f"🏟️ {jogo['home']} x {jogo['away']}\n"
                                       f"⏱️ Tempo: {minuto}'\n"
                                       f"🚩 Cantos: {cantos} | ⚔️ Atq: {atq_p}\n"
                                       f"📈 xG: {xg:.2f}")
                                enviar_msg(msg)
                                alertados.add(fid)
            
            time.sleep(40) 
        except Exception as e:
            time.sleep(15)

if __name__ == "__main__":
    monitor()
