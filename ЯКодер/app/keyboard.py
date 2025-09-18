from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup


main = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='Меню ⚙️')],
                                     [KeyboardButton(text='Язык 🌍')],
                                     [KeyboardButton(text='Углубленный режим')]],
                           resize_keyboard=True,
                           input_field_placeholder='Выберите пункт...',)

Web = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Веб-сайт 🖥', url='http://127.0.0.1:5000/reg')]])




menu = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='Прогресс заданий 📈')],
                                     [KeyboardButton(text='Прогресс уроков 📈')],
                                     [KeyboardButton(text='Изученные языки 📋')],
                                     [KeyboardButton(text='Инструкция 📚'),
                                     KeyboardButton(text='⏪')]],
                           resize_keyboard=True,
                           input_field_placeholder='Выберите пункт в меню...')




language = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Java', callback_data='Java')],
    [InlineKeyboardButton(text='Python', callback_data='Python')]])

language_Python = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Информация', callback_data='next_instruction_python')]
])

python_work = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Урок 1', callback_data='python_work_one')],
    [InlineKeyboardButton(text='Урок 2', callback_data='python_work_two')],
    [InlineKeyboardButton(text='Урок 3', callback_data='python_work_three')],
    [InlineKeyboardButton(text='Урок 4', callback_data='python_work_four')],
])

#разметк для инструкции и т.п для языка JAVA
language_Java = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Информация', callback_data='next_instruction')]])

next_work =InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Начать урок', callback_data='next_work')]])

work = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Урок №1', callback_data='work_one')],
    [InlineKeyboardButton(text='Урок №2', callback_data='work_two')],
    [InlineKeyboardButton(text='Урок №3', callback_data='work_three')],
    [InlineKeyboardButton(text='Урок №4', callback_data='work_four')]])




zadacha = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Задачи', callback_data='Zadacha')]])

numberZad = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Задача №1', callback_data='zad_one')],
    [InlineKeyboardButton(text='Задача №2', callback_data='zad_two')],
    [InlineKeyboardButton(text='Задача №3', callback_data='zad_three')],
    [InlineKeyboardButton(text='Задача №4', callback_data='zad_four')],
    [InlineKeyboardButton(text='Задача №5', callback_data='zad_five')]])