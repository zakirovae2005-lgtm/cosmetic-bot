from telegram import Update, ReplyKeyboardMarkup, ReplyKeyboardRemove 
from telegram.ext import ( 
    Application, 
    CommandHandler, 
    MessageHandler, 
    filters, 
    ContextTypes, 
    ConversationHandler 
) 
import os 
import json 
from datetime import datetime 
import pytesseract 
from PIL import Image, ImageEnhance 
import io 
import re 
 
"# ‚αβ Άμβ¥ Ά θ β®ª¥­ αξ¤ " 
TOKEN = "‚€_’…_‡„…‘" 
