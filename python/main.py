from fastapi import FastAPI, UploadFile, Form
from pydantic import BaseModel
import shutil
import os

from ocr import extract_text
from vision import analyze_mammogram
from groq_ai import explain_medical

app = FastAPI(title="Medical AI API")

# -------- MODELS --------
class MedicalQuestion(BaseModel):
    question: str

# # -------- OCR API --------
# @app.post("/ocr")
# async def ocr_api(file: UploadFile):
#     path = f"temp_{file.filename}"
#     with open(path, "wb") as f:
#         shutil.copyfileobj(file.file, f)

#     text = extract_text(path)
#     explanation = explain_medical(text)

#     return {
#         "raw_text": text,
#         "explanation": explanation
#     }

import re

def clean_medical_text(text: str) -> str:
    text = text.replace("\n", " ")
    text = re.sub(r"[^A-Za-z0-9.%:/\- ]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

    
@app.post("/ocr")
async def ocr_api(file: UploadFile):
    try:
        # حفظ الصورة
        path = f"temp_{file.filename}"
        with open(path, "wb") as f:
            shutil.copyfileobj(file.file, f)

        # OCR
        raw_text = extract_text(path)
        clean_text = clean_medical_text(raw_text)

        # شرح طبي
        explanation = explain_medical(clean_text)

        os.remove(path)

        return {
            "raw_text": raw_text,
            "clean_text": clean_text,
            "explanation": explanation
        }

    except Exception as e:
        return {"error": str(e)}
# موموجرام API


# from fastapi import FastAPI, UploadFile, Form
# from groq_ai import explain_medical
# from vision import analyze_mammogram
# from ocr import extract_text
# import shutil

# app = FastAPI()

@app.post("/mammogram-chat")
async def mammogram_chat(
    file: UploadFile,
    user_message: str = Form(...)
):
    # حفظ الصورة مؤقتًا
    path = f"temp_{file.filename}"
    with open(path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # تحليل الصورة
    analysis = analyze_mammogram()  # حالياً مودل تجريبي
    ocr_text = extract_text(path)

    # دمج الرسالة النصية مع التحليل
    prompt = f"User message: {user_message}\n\nOCR text: {ocr_text}\n\nImage analysis: {analysis}"

    # إرسال كل شيء لمودل Gemma / LLaMA عبر Groq
    response = explain_medical(prompt)

    return {
        "user_message": user_message,
        "ocr_text": ocr_text,
        "image_analysis": analysis,
        "model_response": response
    }

# سيش
# -------- MAMMOGRAM API --------
@app.post("/mammogram")
async def mammogram_api(file: UploadFile):
    analysis = analyze_mammogram()
    explanation = explain_medical(analysis)

    return {
        "analysis": analysis,
        "explanation": explanation
    }
import re

def clean_text(text: str) -> str:
    # استبدال النيو لاين بمسافة
    text = text.replace("\n", " ")
    # إزالة النجوم أو الرموز الغريبة
    text = re.sub(r"[*]", "", text)
    # إزالة الفراغات الزائدة
    text = re.sub(r"\s+", " ", text).strip()
    return text
@app.post("/medical-chat")
async def medical_chat(data: MedicalQuestion):
    raw_answer = explain_medical(data.question)
    answer = clean_text(raw_answer)  # تنظيف النص
    return {
        "question": data.question,
        "answer": answer
    }
