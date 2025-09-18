from aiogram.enums import ParseMode
from aiogram import F, Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from app import chathelp
import app.keyboard as kb
from bot_lessons import lessons, zadachi
from progressBar import lessons_progress_text, tasks_progress_text, get_progress_text
from aiogram import types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from aiogram.filters.command import Command
from bot_lessons import lessons, python_lessons, zadachi


router = Router()

# МЕНЮ И ОСНОВНЫЕ КНОПКИ

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        'Привет! Я твой помощник "ЯКодер", смогу помочь тебе в изучении основ программирования и '
        'частично помочь с написанием кода!',
        reply_markup=kb.main
    )
    await message.answer(
        'Можем начинать уже сейчас, но *ОБЯЗАТЕЛЬНО Ознакомьтесь с ИНСТРУКЦИЕЙ* __(Меню --> Инструкция)__, '
        'после ознакомления выбери интересующий тебя язык!',
        parse_mode=ParseMode.MARKDOWN
    )

@router.message(Command('help'))
async def cmd_help(message: Message):
    await message.answer('Текст по помощи:')

@router.message(F.text == 'Язык 🌍')
async def language(message: Message):
    await message.answer('Выберите язык:', reply_markup=kb.language)

@router.message(F.text == 'Меню ⚙️')
async def language(message: Message):
    await message.answer('Выберите подходящие из списка', reply_markup=kb.menu)


@router.message(lambda message: message.text == "Углубленный режим")
async def send_deep_mode_menu(message: types.Message):
    button = InlineKeyboardButton(
        text="Перейти в углубленный режим",
        callback_data="deep_mode"
    )
    keyboard = InlineKeyboardMarkup(inline_keyboard=[[button]])
    await message.answer("Выберите режим:", reply_markup=keyboard)

@router.callback_query(lambda callback_query: callback_query.data == "deep_mode")
async def deep_mode_callback_handler(callback_query: types.CallbackQuery):
    # Указываем URL вашего мини-приложения (убедитесь, что адрес правильный)
    web_app_info = WebAppInfo(url="https://tanag-naklz111zoro.amvera.io/")
    button = InlineKeyboardButton(
        text="Открыть мини-приложение",
        web_app=web_app_info
    )
    keyboard = InlineKeyboardMarkup(inline_keyboard=[[button]])
    await callback_query.message.edit_text(
        "Нажмите кнопку ниже для открытия мини-приложения:",
        reply_markup=keyboard
    )
    await callback_query.answer()

    
@router.message(F.text == '⏪')
async def exit_menu(message: Message):
    await message.answer('Назад', reply_markup=kb.main)

@router.message(F.text == 'Изученные языки 📋')
async def studied_languages(message: Message):
    await message.answer('Изученные языки:', reply_markup=kb.menu)

@router.message(F.text == 'Инструкция 📚')
async def instruction(message: Message):
    await message.answer(
        '''Инструкция: И так... Интересно учить языки? Если да, нажми на кнопку "Языки" и начни изучение. 
Также вы можете задать вопросы, связанные с языком Java.
        
Но важно! Задвать вопросы нужно четко, ясно и по смыслу. 
Начинать вопрос желательно со слов: Что, Зачем, Почему и т.д. Без набора рандомных символов, общения и просьбы привести примеры. 
Все предложения должны оканчиваться на "?" знак.
Также важно: употребление слова Java – нужно писать на русском "джава/Джава".
Бот может ошибаться – хех, но все мы люди, у всех есть ошибки. В дальнейшем этих ошибок будет намного меньше.''',
        reply_markup=kb.menu
    )





@router.callback_query(F.data == 'Python')
async def python_course(callback: CallbackQuery):
    await callback.message.answer(
        '''Вы выбрали курс Python!

Курс поможет вам освоить основы Python, научиться работать с синтаксисом, функциями, условными конструкциями и циклами.

Нажмите "Информация", чтобы узнать подробнее.''',
        reply_markup=kb.language_Python
    )
    
    
@router.callback_query(F.data == 'next_instruction_python')
async def send_instruction_python(callback: CallbackQuery):
    await callback.message.answer(
        '''Информация по Python:
- Python — интерпретируемый язык с динамической типизацией.
- Подходит для быстрого прототипирования и автоматизации.
- Прост в изучении благодаря лаконичному синтаксису.

Готовы начать урок? Нажмите кнопку "Начать урок".''',
        reply_markup=kb.python_work  
    )

@router.callback_query(F.data == 'python_work_one')
async def python_work1(callback: CallbackQuery):
    user_id = callback.from_user.id
    lesson_data = python_lessons[1]
    text = f"Урок {lesson_data['title']}\n{lesson_data['content']}"
   
    mark_lesson_completed(user_id, f"python_{1}")
    await callback.message.answer(text=text, reply_markup=kb.python_work, parse_mode=ParseMode.MARKDOWN)
    
def python_lessons_progress_text(user_id):

    user_data = user_progress.get(user_id, {})
    
    completed = len([lesson_id for lesson_id in user_data.get("lessons", set()) if str(lesson_id).startswith("python_")])
    total = len(python_lessons)
    return f"🐍 Пройдено уроков Python: {completed}/{total}"

@router.message(F.text == 'Прогресс Python 📈')
async def show_python_lessons_progress_handler(message: Message):
    user_id = message.from_user.id
    progress_text = python_lessons_progress_text(user_id)
    await message.answer(text=progress_text, parse_mode=ParseMode.MARKDOWN)


@router.callback_query(F.data == 'python_work_two')
async def python_work2(callback: CallbackQuery):
    user_id = callback.from_user.id
    lesson_data = python_lessons[2]
    text = f"Урок {lesson_data['title']}\n{lesson_data['content']}"
    mark_lesson_completed(user_id, f"python_{2}")
    await callback.message.answer(text=text, reply_markup=kb.python_work, parse_mode=ParseMode.MARKDOWN)
    
@router.callback_query(F.data == 'python_work_three')
async def python_work3(callback: CallbackQuery):
    user_id = callback.from_user.id
    lesson_data = python_lessons[3]
    text = f"Урок {lesson_data['title']}\n{lesson_data['content']}"
    mark_lesson_completed(user_id, f"python_{3}")
    await callback.message.answer(text=text, reply_markup=kb.python_work, parse_mode=ParseMode.MARKDOWN)


@router.callback_query(F.data == 'python_work_four')
async def python_work4(callback: CallbackQuery):
    user_id = callback.from_user.id
    lesson_data = python_lessons[4]
    text = f"Урок {lesson_data['title']}\n{lesson_data['content']}"
    mark_lesson_completed(user_id, f"python_{4}")
    await callback.message.answer(text=text, reply_markup=kb.python_work, parse_mode=ParseMode.MARKDOWN)


@router.callback_query(F.data == 'Java')
async def java_course(callback: CallbackQuery):
    await callback.message.answer(
        '''Ну что-же, вы выбрали Java, тогда приступим.

К курсу обучения вы можете приступить в любое время и продолжить его. Но для начала прочитайте информацию...''',
        reply_markup=kb.language_Java
    )

@router.callback_query(F.data == 'next_instruction')
async def send_instruction(callback: CallbackQuery):
    await callback.message.answer(
        '''Информация: Общие сведения:
- Java — это высокоуровневый, объектно-ориентированный язык программирования, разработанный компанией Sun Microsystems (сейчас принадлежит Oracle).
- Первоначально выпущен в 1995 году.
- Является кросс-платформенным языком благодаря концепции "Write Once, Run Anywhere" (WORA), что означает, что код, написанный на Java, может выполняться на любой платформе с установленной JVM.

Основные характеристики:
- Объектно-ориентированный: Java поддерживает основные принципы ООП — инкапсуляцию, наследование, полиморфизм.
- Строго типизированный: Все переменные должны быть объявлены с указанием типа данных.
- Автоматическое управление памятью: Java использует сборщик мусора для автоматического управления памятью.
- Богатая стандартная библиотека: Java предоставляет обширный набор встроенных классов и библиотек для работы с данными, сетями, графикой и многопоточностью.

Библиотеки и фреймворки:
- Java Standard Edition (SE): основная библиотека Java.
- Java Enterprise Edition (EE): библиотеки для создания крупных корпоративных приложений.
- JavaFX: для создания графических интерфейсов.
- Spring: популярный фреймворк для разработки веб-приложений.
- Hibernate: фреймворк для работы с базами данных.

Инструменты разработки:
- IDE: IntelliJ IDEA, Eclipse, NetBeans.
- Системы сборки: Maven, Gradle.

Заключение:
Java остается одним из самых популярных языков программирования в мире, широко используемым в веб-разработке, мобильных приложениях (особенно для Android) и программировании на серверной стороне.''',
        reply_markup=kb.next_work
    )

# УРОКИ

@router.callback_query(F.data == 'next_work')
async def next_work(callback: CallbackQuery):
    await callback.message.answer('Выберите урок! Советуем идти по порядку', reply_markup=kb.work)

# Хранилище прогресса
# user_progress: {user_id: {"lessons": set(), "tasks": set()}}
user_progress = {}

def mark_lesson_completed(user_id, lesson_id):
    if user_id not in user_progress:
        user_progress[user_id] = {"lessons": set(), "tasks": set()}
    user_progress[user_id]["lessons"].add(lesson_id)

def mark_task_viewed(user_id, task_id):
    if user_id not in user_progress:
        user_progress[user_id] = {"lessons": set(), "tasks": set()}
    user_progress[user_id]["tasks"].add(task_id)

def lessons_progress_text(user_id):
    completed = len(user_progress.get(user_id, {}).get("lessons", []))
    total = len(lessons)
    return f"📘 Пройдено уроков: {completed}/{total}"

def tasks_progress_text(user_id):
    completed = len(user_progress.get(user_id, {}).get("tasks", []))
    total = len(zadachi)
    return f"📝 Просмотрено заданий: {completed}/{total}"

@router.message(F.text == 'Прогресс уроков 📈')
async def show_lessons_progress_handler(message: Message):
    user_id = message.from_user.id
    progress_text = lessons_progress_text(user_id)
    await message.answer(text=progress_text, parse_mode=ParseMode.MARKDOWN)

@router.message(F.text == 'Прогресс заданий 📈')
async def show_tasks_progress_handler(message: Message):
    user_id = message.from_user.id
    progress_text = tasks_progress_text(user_id)
    await message.answer(text=progress_text, parse_mode=ParseMode.MARKDOWN)

# Обработчики для уроков



    
@router.callback_query(F.data == 'work_one')
async def work1(callback: CallbackQuery):
    user_id = callback.from_user.id
    lesson_data = lessons[1]
    text = f"Урок {lesson_data['title']} {lesson_data['content']}"
    mark_lesson_completed(user_id, 1)
    await callback.message.answer(text=text, reply_markup=kb.work, parse_mode=ParseMode.MARKDOWN)

@router.callback_query(F.data == 'work_two')
async def work2(callback: CallbackQuery):
    user_id = callback.from_user.id
    lesson_data = lessons[2]
    text = f"Урок {lesson_data['title']} {lesson_data['content']}"
    mark_lesson_completed(user_id, 2)
    await callback.message.answer(text=text, reply_markup=kb.work, parse_mode=ParseMode.MARKDOWN)

@router.callback_query(F.data == 'work_three')
async def work3(callback: CallbackQuery):
    user_id = callback.from_user.id
    lesson_data = lessons[3]
    text = f"Урок {lesson_data['title']} {lesson_data['content']}"
    mark_lesson_completed(user_id, 3)
    await callback.message.answer(text=text, reply_markup=kb.work, parse_mode=ParseMode.MARKDOWN)

@router.callback_query(F.data == 'work_four')
async def work4(callback: CallbackQuery):
    user_id = callback.from_user.id
    lesson_data = lessons[4]
    text = f"Урок {lesson_data['title']} {lesson_data['content']}"
    mark_lesson_completed(user_id, 4)
    await callback.message.answer(text=text, parse_mode=ParseMode.MARKDOWN)
    await callback.message.answer(
        'ПОЗДРАВЛЕМ ВАС С ОЗНОКОМЛЕНИЕМ ЯЗЫКА JAVA! Хотите укрепить пройденный материал? – Тогда мы подготовили для вас небольшие задачки, приступайте уже сейчас',
        reply_markup=kb.zadacha
    )
    
@router.callback_query(F.data == 'Zadacha')
async def next_work(callback: CallbackQuery):
    await callback.message.answer('Выберите Задачу! Советуем идти по порядку', reply_markup=kb.numberZad, parse_mode=ParseMode.MARKDOWN)
    

@router.callback_query(F.data == 'zad_one')
async def zad1(callback: CallbackQuery):
    print(f"Получен callback: {callback.data}")  # Логирование
    user_id = callback.from_user.id
    mark_task_viewed(user_id, 1)
    zad = zadachi[1]
    text = f"Задача №1 {zad['content']}"
    await callback.message.answer(text=text, reply_markup=kb.numberZad, parse_mode=ParseMode.MARKDOWN)


@router.callback_query(F.data == 'zad_two')
async def zad2(callback: CallbackQuery):
    user_id = callback.from_user.id
    mark_task_viewed(user_id, 2)
    zad = zadachi[2]
    text = f"Задача №2 {zad['content']}"
    await callback.message.answer(text=text, reply_markup=kb.numberZad, parse_mode=ParseMode.MARKDOWN)

@router.callback_query(F.data == 'zad_three')
async def zad3(callback: CallbackQuery):
    user_id = callback.from_user.id
    mark_task_viewed(user_id, 3)
    zad = zadachi[3]
    text = f"Задача №3 {zad['content']}"
    await callback.message.answer(text=text, reply_markup=kb.numberZad, parse_mode=ParseMode.MARKDOWN)

@router.callback_query(F.data == 'zad_four')
async def zad4(callback: CallbackQuery):
    user_id = callback.from_user.id
    mark_task_viewed(user_id, 4)
    zad = zadachi[4]
    text = f"Задача №4 {zad['content']}"
    await callback.message.answer(text=text, reply_markup=kb.numberZad, parse_mode=ParseMode.MARKDOWN)

@router.callback_query(F.data == 'zad_five')
async def zad5(callback: CallbackQuery):
    user_id = callback.from_user.id
    mark_task_viewed(user_id, 5)
    zad = zadachi[5]
    text = f"Задача №5 {zad['content']}"
    await callback.message.answer(text=text, reply_markup=kb.numberZad, parse_mode=ParseMode.MARKDOWN)

# Общий обработчик для сообщений (например, для общения с ботом)
@router.message()
async def process_message(message: Message):
    user_input = message.text
    lang_detected = 'ru' if any('а' <= c <= 'я' for c in user_input.lower()) else 'en'
    translated_input = chathelp.translate_text(user_input, src=lang_detected, dest='en')
    
    if not translated_input:
        await message.answer("Ошибка перевода. Попробуйте снова.")
        return
    
    response = await chathelp.async_generate_response(translated_input)
    if not response:
        await message.answer("Ошибка при генерации ответа.")
        return
    
    translated_response = chathelp.translate_text(response, src='en', dest='ru')
    if not translated_response:
        await message.answer("Ошибка при переводе ответа.")
        return
    
    await message.answer(translated_response)




