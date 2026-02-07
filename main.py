import telebot
import os
from gtts import gTTS
from pydub import AudioSegment

# --- ⚙️ الإعدادات الأساسية ---
API_TOKEN = '7749904898:AAGwlqksRmI5mztQX3jYCxxtgUrKrp-Eaqk'
AMJAD_LINK = "@amjad_bot" 

bot = telebot.TeleBot(API_TOKEN)

def process_voice_male(in_file, out_file):
    try:
        sound = AudioSegment.from_file(in_file)
        pitch = 0.85 # جعل الصوت خشن (رجالي)
        sound._spawn(sound.raw_data, overrides={'frame_rate': int(sound.frame_rate * pitch)}).set_frame_rate(sound.frame_rate).export(out_file, format="ogg", codec="libopus")
        return True
    except Exception as e:
        print(f"Voice Processing Error: {e}")
        return False

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "✅ أهلاً بك في نظام أمجد المتطور!\nأرسل لي أي نص وسأقوم بتحويله لصوت رجالي فخم فوراً.")

@bot.message_handler(func=lambda m: True)
def handle_logic(message):
    try:
        text = message.text
        bot.send_chat_action(message.chat.id, 'record_audio')
        
        # ملفات مؤقتة
        mp3_tmp = f"t_{message.message_id}.mp3"
        ogg_tmp = f"v_{message.message_id}.ogg"
        
        # تحويل النص إلى صوت (عبر gTTS)
        tts = gTTS(text=text[:250], lang='ar')
        tts.save(mp3_tmp)
        
        # معالجة الصوت لجعله خشناً وإرساله
        if process_voice_male(mp3_tmp, ogg_tmp):
            with open(ogg_tmp, 'rb') as v:
                bot.send_voice(message.chat.id, v, caption=f"🚀 تم التحويل بنجاح\n🔗 {AMJAD_LINK}")
        else:
            # إذا فشلت المعالجة نرسل الصوت العادي
            with open(mp3_tmp, 'rb') as v:
                bot.send_voice(message.chat.id, v, caption="⚠️ (صوت نظامي) لم تكتمل المعالجة")
        
        # تنظيف الملفات
        for f in [mp3_tmp, ogg_tmp]:
            if os.path.exists(f): os.remove(f)
    except Exception as e:
        print(f"Error: {e}")

print("✅ تم تشغيل بوت أمجد بنجاح!")
bot.infinity_polling()

