from aiogram import Router, types, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from config import ADMIN_ID
from keyboards.keyboardslar import asosiy_menu, kurslar_menu, branches_menu

router = Router()

class Malumotlar(StatesGroup):
    course = State()
    name = State()
    phone = State()
    branch = State()
    screenshot = State()

@router.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Xush kelibsiz!", reply_markup=asosiy_menu)

@router.message(F.text == "📚 Kursga Yozilish")
async def choose_course(message: types.Message, state: FSMContext):
    await message.answer("Qaysi kursni tanlaysiz?", reply_markup=kurslar_menu)
    await state.set_state(Malumotlar.course)

@router.callback_query(Malumotlar.course)
async def course_selected(callback: types.CallbackQuery, state: FSMContext):
    await state.update_data(chosen_course=callback.data)
    await callback.message.answer("Ismingizni kiriting:")
    await state.set_state(Malumotlar.name)

@router.message(Malumotlar.name)
async def name_step(message: types.Message, state: FSMContext):
    await state.update_data(full_name=message.text)
    kb = types.ReplyKeyboardMarkup(
        keyboard=[[types.KeyboardButton(text="📞 Raqamni yuborish", request_contact=True)]],
        resize_keyboard=True
    )
    await message.answer("Telefon raqamingizni yuboring:", reply_markup=kb)
    await state.set_state(Malumotlar.phone)

@router.message(Malumotlar.phone, F.text)
async def phone_step_qolda(message: types.Message):
    await message.answer("Iltimos pastagi tugna orqali raqamni kiriting!")

@router.message(Malumotlar.phone, F.contact)
async def phone_step(message: types.Message, state: FSMContext):
    phone = message.contact.phone_number
    await state.update_data(phone_num=phone)
    await message.answer("Filialni tanlang:", reply_markup=branches_menu)
    await state.set_state(Malumotlar.branch)

@router.message(Malumotlar.branch)
async def branch_step(message: types.Message, state: FSMContext):
    await state.update_data(selected_branch=message.text)
    await message.answer("Screenshot yuboring:", reply_markup=types.ReplyKeyboardRemove())
    await state.set_state(Malumotlar.screenshot)

@router.message(Malumotlar.screenshot, F.photo)
async def final_step(message: types.Message, state: FSMContext, bot: types.Bot):
    user_data = await state.get_data()
    report = (
        f"Yangi o'quvchi!\n\nKurs: {user_data['chosen_course']}\n"
        f"Ism: {user_data['full_name']}\nTel: {user_data['phone_num']}\n"
        f"Filial: {user_data['selected_branch']}\nUser: @{message.from_user.username}"
    )
    
    await bot.send_photo(chat_id=ADMIN_ID, photo=message.photo[-1].file_id, caption=report)
    await message.answer("Rahmat! Ma'lumotlar yuborildi.", reply_markup=asosiy_menu)
    await state.clear()