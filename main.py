# -*- coding: utf-8 -*-
TOPIC = "ایک چھوٹی ہتھنی ایلی سیکھتی ہے کہ اگر ہم کوشش کرتے رہیں اور ہار نہ مانیں تو مشکل کام بھی کر سکتے ہیں۔"
LANGUAGE = "ur"

ELLIE = "Ellie, a cute little baby elephant with soft grey skin, big round ears, a tiny pink bow on her head, and big friendly eyes"
BHOLU = "Bholu, a wise old green tortoise with round glasses and a brown patterned shell"
CHULBULI = "Chulbuli, a cheerful small yellow bird with orange cheeks and a tiny blue scarf"
LOCATION = "a sunny green jungle clearing with a big mango tree, a small blue pond, and colorful flowers"
STYLE = "flat-color 2D children's book cartoon style, bright cheerful colors, clean shapes, no text, no words, no watermark, child-safe, not scary"

# speaker, urdu, english, lesson_urdu, image_action, chars_in_frame
SCENES = [
 ("راوی","ایک خوبصورت جنگل میں ایلی نام کی چھوٹی ہتھنی رہتی تھی۔ وہ کھیلنا، ہنسنا اور نئی چیزیں سیکھنا بہت پسند کرتی تھی۔",
  "In a beautiful jungle lived a little elephant named Ellie. She loved playing, laughing, and learning new things.",
  "سیکھنے کا شوق اچھی عادت ہے۔", f"{ELLIE} smiling and waving her trunk in {LOCATION}, morning sunshine", ["ellie"]),
 ("راوی","ایک دن ایلی نے آم کے درخت پر بڑے بڑے پکے آم دیکھے۔ اس کا دل چاہا کہ وہ خود آم توڑ کر کھائے۔",
  "One day Ellie saw big ripe mangoes on the mango tree. She wanted to pick and eat a mango herself.",
  "اپنا مقصد صاف رکھو۔", f"{ELLIE} looking up excitedly at ripe mangoes hanging high on a big mango tree in {LOCATION}", ["ellie"]),
 ("ایلی","واہ! یہ آم کتنے مزے کے لگ رہے ہیں۔ میں اپنی سونڈ سے ایک آم ضرور توڑوں گی، بس دیکھتے جاؤ!",
  "Wow! These mangoes look so tasty. I will surely pick one with my trunk, just watch!",
  "خود پر بھروسا رکھو۔", f"{ELLIE} stretching her trunk up toward a mango, determined happy face, in {LOCATION}", ["ellie"]),
 ("راوی","ایلی نے سونڈ اوپر کی، مگر آم بہت اونچا تھا۔ وہ اچھلی، پھر بھی آم اس کے ہاتھ نہ آیا۔",
  "Ellie raised her trunk, but the mango was too high. She jumped, yet still could not reach it.",
  "پہلی کوشش میں ناکامی عام بات ہے۔", f"{ELLIE} jumping up trying to reach a high mango, trunk stretched, mango just out of reach, in {LOCATION}", ["ellie"]),
 ("چلبلّی","ایلی، تم سے یہ نہیں ہوگا! آم بہت اونچا ہے اور تم بہت چھوٹی ہو۔ چھوڑ دو اس کوشش کو!",
  "Ellie, you can't do this! The mango is too high and you are too small. Give up this try!",
  "دوسروں کی بات سے دل نہ ہارو۔", f"{CHULBULI} flying near {ELLIE} who looks a little sad under the mango tree in {LOCATION}", ["ellie","chulbuli"]),
 ("ایلی","نہیں چلبلّی، میں ہار نہیں مانوں گی۔ اگر میں کوشش کرتی رہوں تو ایک دن ضرور کامیاب ہوں گی۔",
  "No Chulbuli, I will not give up. If I keep trying, one day I will surely succeed.",
  "ہار نہ ماننا کامیابی کی کنجی ہے۔", f"{ELLIE} standing brave and determined, trunk raised, {CHULBULI} watching surprised, in {LOCATION}", ["ellie","chulbuli"]),
 ("راوی","ایلی نے ایک بڑا پتھر دھکیلا اور اس پر چڑھ گئی۔ مگر پتھر ہلا اور وہ دھپ سے نیچے گر گئی۔",
  "Ellie pushed a big rock and climbed on it. But the rock wobbled and she fell down with a thump.",
  "گر کر اٹھنا بھی سیکھنا ہے۔", f"{ELLIE} sitting on soft grass after slipping off a big round rock, surprised but unhurt, mangoes above, in {LOCATION}", ["ellie"]),
 ("ایلی","اوہ! میں گر گئی، مگر مجھے چوٹ نہیں لگی۔ کوئی بات نہیں، میں کوئی اور طریقہ سوچوں گی۔",
  "Oh! I fell, but I am not hurt. Never mind, I will think of another way.",
  "غلطی سے نیا طریقہ سیکھو۔", f"{ELLIE} getting up smiling bravely beside the rock, thinking pose with trunk on chin, in {LOCATION}", ["ellie"]),
 ("بھولو","بیٹی ایلی، مشکل کام ایک ہی کوشش سے نہیں ہوتا۔ آہستہ آہستہ، قدم بہ قدم آگے بڑھو، یہی اصل راز ہے۔",
  "Dear Ellie, hard work is not done in one try. Move slowly, step by step; that is the real secret.",
  "قدم بہ قدم آگے بڑھو۔", f"{BHOLU} kindly talking to {ELLIE} under the mango tree in {LOCATION}", ["ellie","bholu"]),
 ("بھولو","دیکھو، پہلے چھوٹے پتھر رکھو، پھر بڑے۔ اس طرح تمہاری سیڑھی بنے گی اور تم اوپر پہنچ جاؤ گی۔",
  "Look, first place small stones, then bigger ones. That way your steps will form and you will reach up.",
  "اچھا منصوبہ کام آسان کرتا ہے۔", f"{BHOLU} pointing at small and big stones arranged like steps, {ELLIE} listening happily, in {LOCATION}", ["ellie","bholu"]),
 ("راوی","ایلی نے بھولو کی بات مانی۔ اس نے ایک ایک کر کے پتھر رکھے اور مضبوط سیڑھی بنائی۔",
  "Ellie listened to Bholu. She placed stones one by one and built strong steps.",
  "بڑوں کی بات سننا فائدہ دیتا ہے۔", f"{ELLIE} carefully placing stones to build steps under the mango tree, {BHOLU} watching, in {LOCATION}", ["ellie","bholu"]),
 ("چلبلّی","واہ ایلی! تم نے تو کمال کر دیا۔ میں بھی تمہاری مدد کروں گی، یہ چھوٹا پتھر میں لاتی ہوں!",
  "Wow Ellie! You did amazing. I will help you too; I will bring this small stone!",
  "مل کر کام کرنا آسان ہوتا ہے۔", f"{CHULBULI} carrying a tiny pebble in her beak helping {ELLIE} build stone steps in {LOCATION}", ["ellie","chulbuli"]),
 ("راوی","اب ایلی آہستہ آہستہ سیڑھی پر چڑھی۔ ایک قدم، دو قدم، تین قدم، اور آم اس کے قریب آ گیا۔",
  "Now Ellie slowly climbed the steps. One step, two steps, three steps, and the mango came close.",
  "صبر سے منزل قریب آتی ہے۔", f"{ELLIE} climbing stone steps carefully toward a ripe mango, trunk reaching out, in {LOCATION}", ["ellie"]),
 ("ایلی","میں نے کر دکھایا! دیکھو، آم میرے ہاتھ میں ہے۔ کوشش کرتے رہنے سے مشکل کام بھی ہو جاتا ہے!",
  "I did it! Look, the mango is in my trunk. By keeping trying, even hard work becomes possible!",
  "کوشش رنگ لاتی ہے۔", f"{ELLIE} proudly holding a big ripe mango in her trunk on top of stone steps, celebrating, in {LOCATION}", ["ellie"]),
 ("راوی","آج کا سبق یہ ہے: ہار نہ مانو، قدم بہ قدم کوشش کرو، اور بڑوں کی اچھی بات ضرور سنو۔",
  "Today's lesson is: never give up, try step by step, and always listen to elders' good advice.",
  "آج کا سبق یاد رکھو۔", f"{ELLIE} sharing mango slices with {BHOLU} and {CHULBULI} sitting together happily in {LOCATION}", ["ellie","bholu","chulbuli"]),
 ("ایلی","دوستو، اب آپ بتائیں: آپ کس چیز کی کوشش کرتے رہیں گے؟ یاد رکھیں، کوشش کرنے والوں کی کبھی ہار نہیں ہوتی!",
  "Friends, now you tell: what will you keep trying? Remember, those who keep trying never truly lose!",
  "آپ کس چیز کی کوشش کرتے رہیں گے؟", f"{ELLIE} waving goodbye to the viewer with {BHOLU} and {CHULBULI} beside her, sunset in {LOCATION}", ["ellie","bholu","chulbuli"]),
]

# ============ PIPELINE (edit TOPIC / LANGUAGE / SCENES above) ============
import json, math, os, subprocess, sys, urllib.parse
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import arabic_reshaper
from bidi.algorithm import get_display

BASE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1280, 720, 24
FONT_UR = os.path.join(BASE, "NotoNastaliqUrdu.ttf")
if not os.path.exists(FONT_UR):
    FONT_UR = "/usr/share/fonts/truetype/noto/NotoNaskhArabic-Bold.ttf"
SPEAKER_KEY = {"راوی":"narrator","ایلی":"ellie","بھولو":"bholu","چلبلّی":"chulbuli"}
SPEAKER_COLOR = {"narrator":(255,210,90),"ellie":(255,150,190),"bholu":(140,230,160),"chulbuli":(255,190,80)}
# pitch factor per character (voice differentiation), tempo applied later globally
PITCH = {"narrator":1.0,"ellie":1.18,"bholu":0.82,"chulbuli":1.32}

def ur(text):
    # Pillow+libraqm shapes joined RTL Urdu correctly from raw text.
    # (arabic_reshaper+bidi presentation forms render as tofu in Nastaliq, verified in test frame;
    #  reshaper/bidi kept as documented fallback if raqm is unavailable.)
    from PIL import features
    if features.check("raqm"):
        return text
    return get_display(arabic_reshaper.reshape(text))
TXT = {"direction":"rtl","language":"ur"}

def font(size): return ImageFont.truetype(FONT_UR, size)

def run(cmd, **kw): subprocess.run(cmd, check=True, **kw)

def duration(path):
    out = subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",path])
    return float(out)

def tts_urdu(text, out):
    """edge-tts -> gTTS -> Google Translate TTS (ur). First that works wins."""
    # 1) edge-tts
    try:
        import asyncio, edge_tts
        async def go():
            await edge_tts.Communicate(text, "ur-PK-UzmaNeural").save(out)
        asyncio.run(asyncio.wait_for(go(), timeout=25))
        if os.path.getsize(out) > 2000: return "edge-tts ur-PK"
    except Exception as e:
        print("edge-tts failed:", type(e).__name__)
    # 2) gTTS library
    try:
        from gtts import gTTS
        gTTS(text, lang="ur").save(out)
        if os.path.getsize(out) > 2000: return "gTTS ur"
    except Exception as e:
        print("gTTS failed:", type(e).__name__)
    # 3) Google Translate TTS endpoint (same voice as gTTS)
    url = "https://translate.google.com/translate_tts?ie=UTF-8&client=tw-ob&tl=ur&q=" + urllib.parse.quote(text)
    run(["curl","-s","-m","30","-A","Mozilla/5.0",url,"-o",out])
    if os.path.getsize(out) <= 2000: raise RuntimeError("all Urdu TTS routes failed")
    return "Google TTS ur (gTTS voice)"

def tts_english(text, out):
    url = "https://translate.google.com/translate_tts?ie=UTF-8&client=tw-ob&tl=en&q=" + urllib.parse.quote(text)
    run(["curl","-s","-m","30","-A","Mozilla/5.0",url,"-o",out])
    return "Google TTS en"

# ---------- character avatar with 4 mouth shapes + blink ----------
def draw_avatar(key, mouth, blink, size=190):
    """mouth: 0 closed, 1 small, 2 wide, 3 oo. Returns RGBA image."""
    img = Image.new("RGBA",(size,size),(0,0,0,0)); d = ImageDraw.Draw(img)
    cx = size//2
    # white circle badge
    d.ellipse([4,4,size-4,size-4], fill=(255,255,255,235), outline=(255,180,60,255), width=6)
    if key=="ellie":
        d.ellipse([cx-72,42,cx-18,128], fill=(165,175,195,255))  # ears
        d.ellipse([cx+18,42,cx+72,128], fill=(165,175,195,255))
        d.ellipse([cx-52,34,cx+52,140], fill=(185,195,215,255))  # head
        d.rounded_rectangle([cx-13,92,cx+13,158], radius=12, fill=(175,185,205,255))  # trunk
        # pink bow
        d.polygon([(cx+18,30),(cx+52,16),(cx+52,46)], fill=(255,120,175,255))
        d.polygon([(cx+18,30),(cx-8,16),(cx-8,46)], fill=(255,120,175,255))
        d.ellipse([cx+10,22,cx+28,40], fill=(240,80,150,255))
        eye_y, mouth_y = 78, 150
    elif key=="bholu":
        d.ellipse([cx-66,96,cx+66,172], fill=(120,95,60,255))   # shell
        d.ellipse([cx-48,106,cx+48,164], fill=(150,120,75,255))
        d.ellipse([cx-44,30,cx+44,118], fill=(110,190,120,255)) # head
        eye_y, mouth_y = 68, 100
    elif key=="chulbuli":
        d.ellipse([cx-54,34,cx+54,142], fill=(255,215,70,255))  # head/body
        d.ellipse([cx-62,86,cx-34,114], fill=(255,160,80,255))  # cheeks
        d.ellipse([cx+34,86,cx+62,114], fill=(255,160,80,255))
        d.polygon([(cx-6,36),(cx+8,8),(cx+18,38)], fill=(255,170,40,255))  # crest
        eye_y, mouth_y = 74, 104
    else:  # narrator: open book + star
        d.rounded_rectangle([cx-62,58,cx+62,148], radius=10, fill=(90,140,230,255))
        d.rounded_rectangle([cx-54,66,cx-4,140], radius=6, fill=(255,250,235,255))
        d.rounded_rectangle([cx+4,66,cx+54,140], radius=6, fill=(255,250,235,255))
        for i in range(3):
            y=84+i*18; d.line([cx-44,y,cx-14,y], fill=(150,160,190,255), width=5)
            d.line([cx+14,y,cx+44,y], fill=(150,160,190,255), width=5)
        d.polygon([(cx,18),(cx+9,38),(cx+30,38),(cx+13,50),(cx+19,70),(cx,58),(cx-19,70),(cx-13,50),(cx-30,38),(cx-9,38)], fill=(255,200,50,255))
        return img
    # eyes (blink = lines)
    for ex in (cx-26, cx+26):
        if blink: d.line([ex-11,eye_y,ex+11,eye_y], fill=(40,40,50,255), width=5)
        else:
            d.ellipse([ex-11,eye_y-13,ex+11,eye_y+13], fill=(255,255,255,255))
            d.ellipse([ex-6,eye_y-7,ex+6,eye_y+7], fill=(35,35,45,255))
            d.ellipse([ex-2,eye_y-5,ex+3,eye_y], fill=(255,255,255,255))
    if key=="bholu":  # glasses
        for ex in (cx-26, cx+26): d.ellipse([ex-20,eye_y-20,ex+20,eye_y+20], outline=(70,50,30,255), width=5)
        d.line([cx-6,eye_y,cx+6,eye_y], fill=(70,50,30,255), width=5)
    # mouth shapes
    my = mouth_y
    if key=="chulbuli":  # beak opens
        gap = [2,8,16,6][mouth]
        d.polygon([(cx-18,my),(cx+18,my),(cx,my-6-gap//2)], fill=(245,140,40,255))
        d.polygon([(cx-18,my+4),(cx+18,my+4),(cx,my+8+gap)], fill=(230,110,30,255))
    else:
        if mouth==0: d.arc([cx-18,my-10,cx+18,my+12], 15, 165, fill=(90,50,60,255), width=5)
        elif mouth==1: d.ellipse([cx-13,my-4,cx+13,my+12], fill=(120,45,60,255))
        elif mouth==2:
            d.ellipse([cx-19,my-8,cx+19,my+24], fill=(120,45,60,255))
            d.ellipse([cx-11,my+8,cx+11,my+22], fill=(240,130,150,255))
        else: d.ellipse([cx-9,my-6,cx+9,my+14], fill=(120,45,60,255))
    return img

def wrap_urdu(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur+" "+w).strip()
        if draw.textlength(ur(trial), font=fnt) <= max_w or not cur: cur = trial
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines[:2] if len(lines)<=2 else [lines[0], " ".join(lines[1:])]

def subtitle_bar(speaker_ur, key, text):
    bar = Image.new("RGBA",(W,165),(0,0,0,0)); d = ImageDraw.Draw(bar)
    d.rounded_rectangle([215,4,W-25,161], radius=22, fill=(15,20,35,205))
    f_name, f_text = font(28), font(32)
    name = ur(speaker_ur+":")
    d.text((W-55, 6), name, font=f_name, fill=SPEAKER_COLOR[key]+(255,), anchor="ra",
           stroke_width=2, stroke_fill=(0,0,0,255), **TXT)
    lines = wrap_urdu(d, text, f_text, W-330)
    txt_kw = TXT if any('\u0600' <= c <= '\u06ff' for c in text) else {"direction":"ltr","language":"en"}
    y = 38 if len(lines)>1 else 58
    for ln in lines:
        d.text(((W+190)//2, y), ur(ln), font=f_text, fill=(255,255,255,255), anchor="ma",
               stroke_width=3, stroke_fill=(0,0,0,255), **txt_kw)
        y += 50
    return bar

def loudness_mouths(wav_path, n_frames):
    """Per-frame mouth shape from audio RMS loudness."""
    raw = subprocess.check_output(["ffmpeg","-v","error","-i",wav_path,"-ac","1","-ar","16000","-f","s16le","-"])
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32)/32768.0
    sr = 16000; per = sr//FPS; mouths = []
    for i in range(n_frames):
        seg = x[i*per:(i+1)*per]
        rms = float(np.sqrt(np.mean(seg**2))) if len(seg) else 0.0
        mouths.append(0 if rms<0.02 else 1 if rms<0.07 else 3 if rms<0.11 else 2)
    # smooth: avoid 1-frame flicker to closed inside speech
    for i in range(1,n_frames-1):
        if mouths[i]==0 and mouths[i-1]>0 and mouths[i+1]>0: mouths[i]=1
    return mouths

def ken_burns(img, t, mode):
    """t 0..1. Returns 1280x720 frame."""
    sw, sh = img.size
    if mode==0: scale = 1.28-0.16*t      # zoom out
    elif mode==1: scale = 1.12+0.16*t    # zoom in
    else: scale = 1.22
    cw, ch = int(sw/scale), int(sh/scale)
    if mode==2: x0 = int((sw-cw)*t); y0=(sh-ch)//2        # pan right
    elif mode==3: x0 = int((sw-cw)*(1-t)); y0=(sh-ch)//2  # pan left
    else: x0, y0 = (sw-cw)//2, (sh-ch)//2
    return img.crop((x0,y0,x0+cw,y0+ch)).resize((W,H), Image.LANCZOS)

def render_clip(scene_idx, speaker_ur, text, audio_wav, clip_dur, out_mp4, overlay=None):
    key = SPEAKER_KEY[speaker_ur]
    img = Image.open(os.path.join(BASE,"scenes",f"scene_{scene_idx}.png")).convert("RGB")
    img = img.resize((1600,900), Image.LANCZOS)
    n = int(clip_dur*FPS)
    mouths = loudness_mouths(audio_wav, n)
    avatars = {(m,b): draw_avatar(key,m,b) for m in range(4) for b in (False,True)}
    bar = subtitle_bar(speaker_ur, key, text)
    proc = subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24",
        "-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",audio_wav,
        "-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-shortest",out_mp4], stdin=subprocess.PIPE)
    for i in range(n):
        t = i/max(n-1,1)
        frame = ken_burns(img, t, scene_idx % 4).convert("RGBA")
        # speaking avatar: bob + breathing scale, bottom-left
        bob = int(4*math.sin(i/FPS*2*math.pi*1.4))
        blink = (i % (FPS*3)) < 4
        av = avatars[(mouths[i], blink)]
        frame.alpha_composite(av, (18, H-205+bob))
        frame.alpha_composite(bar, (0, H-165))
        if overlay is not None and i < FPS*2:  # title/lesson overlay first 2s
            frame.alpha_composite(overlay, (0,0))
        proc.stdin.write(frame.convert("RGB").tobytes())
    proc.stdin.close(); proc.wait()
    if proc.returncode: raise RuntimeError(f"clip {scene_idx} render failed")
    return mouths

def card_overlay(title, lines, color=(255,210,90)):
    ov = Image.new("RGBA",(W,H),(0,0,0,0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle([240,90,W-240,90+120+len(lines)*64], radius=28, fill=(15,25,50,215),
                        outline=color+(255,), width=4)
    d.text((W//2,108), ur(title), font=font(54), fill=color+(255,), anchor="ma",
           stroke_width=2, stroke_fill=(0,0,0,255), **TXT)
    y=196
    for ln in lines:
        d.text((W//2,y), ur(ln), font=font(40), fill=(255,255,255,255), anchor="ma",
               stroke_width=2, stroke_fill=(0,0,0,255), **TXT); y+=64
    return ov

def make_music(path, dur=170):
    sr=44100; t=np.arange(int(sr*dur))/sr
    notes=[261.63,329.63,392.0,523.25,392.0,329.63]  # gentle C major arpeggio
    sig=np.zeros_like(t)
    for i,f in enumerate(notes*40):
        start=i*0.9
        if start>dur: break
        seg=(t>=start)&(t<start+1.6)
        env=np.exp(-(t[seg]-start)*2.2)
        sig[seg]+=0.16*np.sin(2*np.pi*f*t[seg])*env + 0.05*np.sin(2*np.pi*f*2*t[seg])*env
    sig=np.clip(sig,-0.9,0.9)
    pcm=(sig*32767).astype(np.int16)
    run(["ffmpeg","-y","-v","error","-f","s16le","-ar",str(sr),"-ac","1","-i","-","-c:a","aac",path],
        input=pcm.tobytes())

def build(lang="ur"):
    os.makedirs(os.path.join(BASE,"audio"),exist_ok=True)
    os.makedirs(os.path.join(BASE,"clips"),exist_ok=True)
    os.makedirs(os.path.join(BASE,"output"),exist_ok=True)
    # story.json / story_en.json
    story={"topic":TOPIC,"language":lang,"scenes":[]}
    story_en={"topic":"Ellie the little elephant learns to keep trying and never give up.","scenes":[]}
    for i,(sp,urdu,en,lesson,action,chars) in enumerate(SCENES,1):
        story["scenes"].append({"scene":i,"speaker":sp,"narration_urdu":urdu,"lesson_urdu":lesson,
            "image_prompt":action+", "+STYLE,"image":f"scenes/scene_{i}.png","characters":chars})
        story_en["scenes"].append({"scene":i,"speaker":sp,"narration_english":en})
    json.dump(story,open(os.path.join(BASE,"story.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=2)
    json.dump(story_en,open(os.path.join(BASE,"story_en.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=2)
    # voices
    raw_files=[]; engine=""
    for i,(sp,urdu,en,lesson,action,chars) in enumerate(SCENES,1):
        raw=os.path.join(BASE,"audio",f"raw_{lang}_{i}.mp3")
        if not (os.path.exists(raw) and os.path.getsize(raw)>2000):
            engine = tts_urdu(urdu,raw) if lang=="ur" else tts_english(en,raw)
        raw_files.append(raw); print(i,sp,round(duration(raw),2),"s")
    total_raw=sum(duration(f) for f in raw_files)
    # target: voice total ~116s so +gaps/cards/crossfades lands 120-150
    tempo=max(0.85,min(1.45,total_raw/122.0))
    print("raw total",round(total_raw,1),"tempo",round(tempo,3),"engine",engine)
    clips=[]; durs=[]
    title_ov=card_overlay("ایلی کی کوشش",["ہار نہ مانو، کوشش کرتے رہو!"])
    lesson_ov=card_overlay("آج کا سبق",["ہار نہ مانو","قدم بہ قدم کوشش کرو","بڑوں کی اچھی بات سنو"])
    for i,(sp,urdu,en,lesson,action,chars) in enumerate(SCENES,1):
        key=SPEAKER_KEY[sp]; pitch=PITCH[key]
        wav=os.path.join(BASE,"audio",f"voice_{lang}_{i}.wav")
        # pitch shift via asetrate, then tempo correction; pad 0.45s tail silence
        run(["ffmpeg","-y","-v","error","-i",raw_files[i-1],
             "-af",f"asetrate=24000*{pitch},aresample=24000,atempo={tempo/pitch:.4f},apad=pad_dur=0.45",
             "-ar","24000",wav])
        d=duration(wav); durs.append(d)
        clip=os.path.join(BASE,"clips",f"clip_{lang}_{i}.mp4")
        ov = title_ov if i==1 else lesson_ov if i==15 else None
        text = urdu if lang=="ur" else en
        render_clip(i,sp,text,wav,d,clip,overlay=ov)
        clips.append(clip); print("clip",i,round(d,2),"s")
    print("sum clips",round(sum(durs),2))
    # music + assemble with crossfades
    music=os.path.join(BASE,"audio","music.m4a"); make_music(music)
    final=os.path.join(BASE,"output",f"final_video_{'urdu' if lang=='ur' else 'english'}.mp4")
    inputs=[]; 
    for c in clips: inputs+=["-i",c]
    inputs+=["-i",music]
    xf=0.35; fc=[]; offset=durs[0]-xf; vprev="[0:v]"; aprev="[0:a]"
    for i in range(1,len(clips)):
        fc.append(f"{vprev}[{i}:v]xfade=transition=fade:duration={xf}:offset={offset:.3f}[v{i}]")
        fc.append(f"{aprev}[{i}:a]acrossfade=d={xf}[a{i}]")
        vprev,aprev=f"[v{i}]",f"[a{i}]"; offset+=durs[i]-xf
    total=offset+xf
    fc.append(f"{aprev}volume=1.0[voice]")
    fc.append(f"[{len(clips)}:a]atrim=0:{total:.3f},volume=0.13,afade=t=out:st={total-2:.3f}:d=2[mus]")
    fc.append("[voice][mus]amix=inputs=2:duration=first:dropout_transition=0[aout]")
    run(["ffmpeg","-y","-v","error"]+inputs+["-filter_complex",";".join(fc),
         "-map",vprev,"-map","[aout]","-c:v","libx264","-pix_fmt","yuv420p","-r",str(FPS),
         "-c:a","aac","-shortest",final])
    print("FINAL",final,round(duration(final),2),"s")
    # scene grid
    grid=Image.new("RGB",(1024,576),(20,20,30))
    for i in range(16):
        im=Image.open(os.path.join(BASE,"scenes",f"scene_{i+1}.png")).resize((256,144))
        grid.paste(im,((i%4)*256,(i//4)*144))
    grid.save(os.path.join(BASE,"output","scenes_grid.png"))
    return final

if __name__=="__main__":
    lang = sys.argv[1] if len(sys.argv)>1 else LANGUAGE
    build(lang)
