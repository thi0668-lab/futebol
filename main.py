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
        scraper.post(url, json={
            'chat_id': CHAT_ID,
            'text': texto
        }, timeout=10)
    except Exception as e:
        print("Erro ao enviar mensagem:", e)

def monitor():
    enviar_msg("🚀 Robô iniciado - modo TESTE (cantos >= 1)")

    while True:
        try:
            res = scraper.get(
                "https://futebol-liberado-api.vercel.app/api/livescore",
                timeout=20
            ).json()

            jogos = res.get('matches', [])
            print(f"Jogos encontrados: {len(jogos)}")

            for jogo in jogos:

                # minuto seguro (corrige 45+2 etc)
                minuto_raw = str(jogo.get('minute', '0'))
                try:
                    minuto = int(minuto_raw.split('+')[0])
                except:
                    minuto = 0

                placar = jogo.get('score', "0-0")
                fid = jogo.get('id')

                # condição principal
                if placar == "0-0":
                    if (28 <= minuto <= 32) or (73 <= minuto <= 77):

                        if fid not in alertados:

                            cantos = int(jogo.get('corners') or 0)

                            # 🔥 TESTE SIMPLES
                            if cantos >= 1:

                                msg = (
                                    f"🔥 TESTE - OPORTUNIDADE\n"
                                    f"{jogo.get('home')} x {jogo.get('away')}\n"
                                    f"Minuto: {minuto}'\n"
                                    f"Cantos: {cantos}"
                                )

                                print("ALERTA ENVIADO:", msg)
                                enviar_msg(msg)
                                alertados.add(fid)

            # limpa memória se crescer muito
            if len(alertados) > 500:
                alertados.clear()

            time.sleep(40)

        except Exception as e:
            print("Erro geral:", e)
            time.sleep(15)

if __name__ == "__main__":
    monitor()
