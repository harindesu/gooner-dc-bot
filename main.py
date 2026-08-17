import os
import sys
import discord
from discord.ext import commands
from flask import Flask
from threading import Thread
from dotenv import load_dotenv

# .env dosyasından çevre değişkenlerini yükle
load_dotenv()

# --- 7/24 Aktif Tutma Web Sunucusu (Flask) ---
app = Flask('')

@app.route('/')
def home():
    return "Bot 7/24 Aktif!"

def run_flask():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run_flask)
    t.daemon = True
    t.start()

# --- Discord Bot Ayarları ---
intents = discord.Intents.default()
intents.message_content = True  # Mesaj okuma izni

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'\n[BAŞARILI] {bot.user.name} olarak giriş yapıldı!')
    print('Bot şu an aktif ve komutları dinliyor...\n')

@bot.command()
async def ping(ctx):
    await ctx.send("Pong! 🏓")

# --- Başlatma Mantığı ---
if __name__ == "__main__":
    keep_alive()  # Web sunucusunu başlatır
    
    token = os.getenv("DISCORD_TOKEN")
    
    if not token:
        print("\n[HATA] .env dosyasında DISCORD_TOKEN bulunamadı!")
        print("Lütfen .env dosyasının içine 'DISCORD_TOKEN=your_token' yazdığınızdan emin olun.")
        input("\nPencereyi kapatmak için Enter'a basın...")
        sys.exit(1)

    try:
        bot.run(token)
    except discord.errors.LoginFailure:
        print("\n[HATA] Bot Tokeniniz GEÇERSİZ veya İPTAL EDİLMİŞ!")
        print("Çözüm: Discord Developer Portal > Bot sekmesine gidip 'Reset Token' deyin ve yeni tokeni .env dosyasına yapıştırın.")
        input("\nPencereyi kapatmak için Enter'a basın...")
    except Exception as e:
        print(f"\n[BEKLENMEYEN HATA]: {e}")
        input("\nPencereyi kapatmak için Enter'a basın...")
