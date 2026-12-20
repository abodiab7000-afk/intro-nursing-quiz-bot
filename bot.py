import os
import random
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("Set the BOT_TOKEN environment variable before running the bot.")

# Source: Nursing Question Bank For Final Exam.pdf, Introduction section only.
# T/F answers are taken from the file. MCQ answer keys follow the marked answers
# in the uploaded question-bank pages.
TF = [
    ("The sagittal plane is an imaginary vertical plane passing through the center of the body, dividing it into equal right and left halves.", False, "The median plane divides the body into equal right and left halves."),
    ("The coronal plane divides the body into anterior and posterior parts.", True, "The coronal (frontal) plane separates anterior and posterior parts."),
    ("The term proximal means any structure nearer to the roots of the limbs (trunk).", True, "Proximal means nearer to the trunk or point of origin."),
    ("A structure nearer to the median plane than another is said to be medial to the other.", True, "Medial means nearer to the body's midline."),
    ("The term superficial means any structure far away from the roots of the limbs (trunk).", False, "Superficial means nearer to the body surface; distal describes farther from the limb's root."),
    ("The term anterior means any structure nearer to the front of the body.", True, "Anterior means toward the front."),
    ("The term superior means any structure closer to the feet.", False, "Inferior means closer to the feet; superior means toward the head."),
    ("Flexion is approximation of the anterior surface of the forearm to the anterior surface of the arm.", True, "This describes flexion at the elbow."),
    ("Flexion means straightening of the joint.", False, "Straightening is extension."),
    ("Rotation is movement of a body part around its long axis.", True, "Rotation occurs around the longitudinal axis."),
    ("Abduction of a limb is movement of the limb toward the body.", False, "Abduction moves away from the midline; adduction moves toward it."),
    ("The epidermis of the skin contains blood vessels.", False, "The epidermis is avascular."),
    ("Hair follicles are invaginations of the epidermis into the dermis.", True, "Hair follicles extend from the epidermis into the dermis."),
    ("The nails are keratinized plates on the anterior surfaces of the tips of the fingers and toes.", False, "Nail plates are on the dorsal surfaces of the tips."),
    ("Hairs are absent in the lips and the palms of the hands.", True, "These areas are normally hairless."),
    ("The superficial fascia contains fat, blood vessels, lymphatic vessels and nerves.", True, "These are contents of superficial fascia."),
    ("Sebaceous glands pour their secretion, sebum, onto the shafts of the hairs.", True, "Sebum commonly reaches the hair follicle and hair shaft."),
    ("The cardiac muscle is voluntary.", False, "Cardiac muscle is involuntary."),
    ("Bipennate muscles have fleshy fibers attached to tendons at angles on both sides.", True, "This is the defining arrangement of bipennate muscle."),
    ("Biceps brachii is classified as a fusiform muscle.", True, "Biceps brachii is a fusiform muscle."),
    ("The sutures of the vault of the skull are fibrous joints.", True, "Sutures are fibrous joints."),
    ("Gomphosis is one of the synovial joints.", False, "Gomphosis is a fibrous joint."),
    ("A primary cartilaginous joint is the union between the epiphysis and diaphysis of a growing bone.", True, "This is a synchondrosis, a primary cartilaginous joint."),
    ("The intervertebral disc is a secondary cartilaginous joint.", True, "Intervertebral symphyses are secondary cartilaginous joints."),
    ("The elbow joint is an example of a hinge joint.", True, "The elbow is a hinge-type synovial joint."),
    ("The shoulder joint is an example of an ellipsoid joint.", False, "The shoulder is a ball-and-socket joint."),
    ("The carpometacarpal joint of the thumb is a saddle joint.", True, "The thumb carpometacarpal joint is a saddle joint."),
    ("The largest sesamoid bone is the vertebra.", False, "The patella is the largest sesamoid bone."),
]

MCQ = [
    ("Which of the following definitions is correct?", ["Horizontal plane divides the body into superficial and deep parts.", "Coronal plane divides the body into anterior and posterior parts.", "Sagittal plane is a vertical plane passing through the center of the body.", "The median plane divides the body into unequal right and left halves."], 1, "The coronal plane divides the body into anterior and posterior parts."),
    ("If the body were sectioned along a ___ plane, it would be divided into ___ portions.", ["Sagittal…anterior and posterior.", "Sagittal…superior and inferior.", "Coronal…superior and inferior.", "Horizontal…superior and inferior."], 3, "The horizontal plane divides the body into superior and inferior portions."),
    ('The terms "anterior" and "medial" mean:', ["Dorsal, and away from midline.", "Dorsal, and near the midline.", "Ventral, and near the midline.", "Ventral, and away from midline."], 2, "Anterior means ventral; medial means near the midline."),
    ("Concerning circumduction, choose one CORRECT statement.", ["It is only one axis of rotation.", "It is a series of flexion/extension and abduction/adduction movements.", "It is only abduction and adduction.", "It occurs in all synovial joints."], 1, "Circumduction combines flexion, extension, abduction and adduction."),
    ("The structure that lies nearer to the feet is called:", ["Inferior.", "Anterior.", "Posterior.", "Superior."], 0, "Inferior means toward the feet."),
    ("The function of the skin is:", ["It protects deeper structures.", "It helps regulate body temperature.", "Secretions from sweat and sebaceous glands have special functions.", "All of the above."], 3, "All listed options are functions of the skin."),
    ("All the following are skin appendages EXCEPT:", ["Nails.", "Superficial fascia.", "Hairs.", "Sebaceous glands."], 1, "Superficial fascia is not a skin appendage."),
    ("Regarding superficial fascia, which statement is FALSE?", ["It contains blood vessels and nerves.", "It is absent in the abdomen.", "It is very thin in the face.", "It is dense in the palms of the hands."], 1, "Superficial fascia is present in the abdomen."),
    ("Which statement is wrong regarding superficial fascia?", ["It is a mixture of loose areolar and adipose tissue.", "It unites the dermis to the underlying deep fascia.", "It is deep to the deep fascia.", "It conducts vessels and nerves supplying the skin and helps prevent heat loss."], 2, "Superficial fascia lies superficial to the deep fascia."),
    ("Regarding deep fascia, choose one false statement:", ["It is thickened in the abdomen allowing it to change its volume.", "It is thickened in the palm of the hand.", "It forms sheaths for muscles.", "It sends intermuscular septa."], 0, "The abdominal wall permits changes in volume; deep fascia forms muscle sheaths and septa."),
    ("Which is incorrect regarding smooth muscles?", ["They are involuntary.", "They are striated.", "Muscles of the uterus are examples.", "Muscles of the intestine are examples."], 1, "Smooth muscle is non-striated."),
    ("Regarding smooth muscles, which is NOT true?", ["Involuntary in nature.", "Found in the viscera.", "Do not have striations.", "Under control of will."], 3, "Smooth muscle is involuntary, not under conscious control."),
    ("An example of an irregular bone is:", ["Scapula.", "Femur.", "Tibia.", "Hip bone."], 3, "The hip bone is classified as an irregular bone."),
    ("Which is FALSE regarding the functions of bones?", ["They form the supporting framework of the body.", "They give attachment to muscles and are essential for locomotion.", "They form sheaths for muscles.", "They serve as levers for muscles."], 2, "Muscle sheaths are formed by fascia, not bones."),
    ("An example of a long bone is:", ["Tarsal.", "Femur.", "Skull.", "Ribs."], 1, "The femur is a long bone."),
    ("An example of a flat bone is:", ["Scapula.", "Hip bone.", "Humerus.", "Carpal."], 0, "The scapula is a flat bone."),
    ("Which of the following is a secondary cartilaginous joint?", ["Elbow joint.", "Hip joint.", "Symphysis pubis.", "Ankle joint."], 2, "The pubic symphysis is a secondary cartilaginous joint."),
    ("Which of the following is NOT a fibrous joint?", ["Sutures.", "Gomphosis.", "Intervertebral disc.", "Syndesmosis."], 2, "An intervertebral disc forms a secondary cartilaginous joint."),
    ("A good example of a ball-and-socket joint is:", ["Elbow joint.", "Wrist joint.", "Ankle joint.", "Shoulder joint."], 3, "The shoulder is a ball-and-socket joint."),
]

LETTERS = ["A", "B", "C", "D"]
# Per-chat quiz state
SESSIONS = {}

def make_quiz():
    questions = []
    for q, answer, explanation in TF:
        questions.append({"kind": "tf", "q": q, "options": ["True", "False"],
                          "correct": 0 if answer else 1, "explanation": explanation})
    for q, opts, correct, explanation in MCQ:
        pairs = list(enumerate(opts))
        random.shuffle(pairs)
        shuffled_opts = [p[1] for p in pairs]
        new_correct = next(i for i, p in enumerate(pairs) if p[0] == correct)
        questions.append({"kind": "mcq", "q": q, "options": shuffled_opts,
                          "correct": new_correct, "explanation": explanation})
    random.shuffle(questions)
    return questions

def keyboard(question, index):
    buttons = []
    for i, option in enumerate(question["options"]):
        label = option if question["kind"] == "tf" else f"{LETTERS[i]}. {option}"
        buttons.append([InlineKeyboardButton(label[:60], callback_data=f"ans:{index}:{i}")])
    return InlineKeyboardMarkup(buttons)

async def send_question(chat_id, context):
    s = SESSIONS.get(chat_id)
    if not s:
        return
    if s["index"] >= len(s["questions"]):
        total = len(s["questions"])
        score = s["score"]
        pct = round(score / total * 100)
        await context.bot.send_message(
            chat_id,
            f"🏁 انتهى امتحان Introduction!\n\n"
            f"النتيجة: {score} من {total}\n"
            f"النسبة: {pct}%\n\n"
            f"لإعادة الامتحان اضغط /quiz"
        )
        SESSIONS.pop(chat_id, None)
        return
    i = s["index"]
    q = s["questions"][i]
    kind = "True / False" if q["kind"] == "tf" else "MCQ"
    await context.bot.send_message(
        chat_id,
        f"📘 Introduction — {i+1}/{len(s['questions'])}\n"
        f"النوع: {kind}\n\n{q['q']}",
        reply_markup=keyboard(q, i)
    )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً بك في Intro Nursing Quiz Bot 🩺\n"
        "الاختبارات من قسم Introduction فقط في بنك الأسئلة.\n\n"
        "اضغط /quiz لبدء امتحان عشوائي من 28 سؤال True/False و19 سؤال MCQ."
    )

async def quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    SESSIONS[chat_id] = {"questions": make_quiz(), "index": 0, "score": 0, "answered": False}
    await update.message.reply_text("بدأ الامتحان! بالتوفيق ❤️")
    await send_question(chat_id, context)

async def answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    try:
        _, q_index, chosen = query.data.split(":")
        q_index, chosen = int(q_index), int(chosen)
    except Exception:
        return
    chat_id = query.message.chat_id
    s = SESSIONS.get(chat_id)
    if not s or q_index != s["index"] or s.get("answered"):
        await query.answer("السؤال ده اتصحح بالفعل أو انتهى الامتحان.", show_alert=True)
        return
    q = s["questions"][q_index]
    correct = chosen == q["correct"]
    s["answered"] = True
    if correct:
        s["score"] += 1
        msg = "✅ إجابة صحيحة!"
    else:
        if q["kind"] == "tf":
            correct_label = q["options"][q["correct"]]
        else:
            correct_label = f"{LETTERS[q['correct']]}. {q['options'][q['correct']]}"
        msg = f"❌ إجابة غير صحيحة.\nالإجابة الصحيحة: {correct_label}"
    await query.edit_message_reply_markup(reply_markup=None)
    await context.bot.send_message(chat_id, f"{msg}\n💡 {q['explanation']}")
    s["index"] += 1
    s["answered"] = False
    await send_question(chat_id, context)

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    SESSIONS.pop(update.effective_chat.id, None)
    await update.message.reply_text("تم إيقاف الامتحان. اكتب /quiz للبدء من جديد.")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("quiz", quiz))
    app.add_handler(CommandHandler("restart", quiz))
    app.add_handler(CommandHandler("stop", cancel))
    app.add_handler(CallbackQueryHandler(answer, pattern=r"^ans:"))
    print("Intro Nursing Quiz Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
