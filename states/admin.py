from aiogram.fsm.state import StatesGroup, State

class AdminState(StatesGroup):
    panel = State()
    add_car = State()
    delete_car = State()
