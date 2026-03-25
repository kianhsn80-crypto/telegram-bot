import asyncio
from pathlib import Path

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    CallbackQuery,
    FSInputFile,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    InputMediaPhoto,
    Message,
    MessageEntity,
)


BOT_TOKEN = "8673324511:AAFJKwUfejWWPAIl--taPCM18mceJ-oRdnk"
BASE_DIR = Path(__file__).resolve().parent
BACK_TEXT = "⬅️ بازگشت"

START_IMAGE_CANDIDATES = (
    "start0.jpg",
    "start0.jpeg",
    "start0.png",
    "start.jpg",
    "start.jpeg",
    "start.png",
    "photo.jpg",
    "photo.jpeg",
    "photo.png",
)

BOT_DESCRIPTION = (
    "⏰ ۲۲ ساعته در دسترس\n"
    "ربات Exchange 24 با دقت و توجه برای کسانی ساخته شده که برای زمان خود ارزش قائل‌اند و راحتی را ترجیح می‌دهند.\n"
    "آفرها، فرصت‌های جدید و داغ‌ترین پیشنهادها با یک نوتیفیکیشن مستقیم به دست شما می‌رسند."
)

BOT_SHORT_DESCRIPTION = "⏰ ۲۲ ساعته در دسترس | Exchange 24 | نرخ‌ها و آفرهای جدید"

START_EMOJI_FOUR = "4️⃣"
START_EMOJI_FOUR_ID = "5825833797962178495"
START_EMOJI_TWO = "2️⃣"
START_EMOJI_TWO_ID = "5825650965499353571"
START_EMOJI_WHITE = "⚪️"
START_EMOJI_WHITE_ID = "5873022839866527761"

START_TEXT = (
    f"به ربات {START_EMOJI_FOUR}{START_EMOJI_TWO} خوش آمدید\n\n"
    "با استفاده از این ربات، همیشه به جدیدترین نرخ‌ها، مسیرهای فعال و به‌روزرسانی‌های مربوط به خرید روبل و سایر ارزها دسترسی خواهید داشت.\n\n"
    "این ربات برای افرادی طراحی شده که به دنبال چنج انواع ارز بدون کمیسیون و با شرایط مطمئن هستند.\n\n"
    "امکاناتی که در اختیار شما قرار می‌گیرد:\n"
    "— خرید روبل به صورت ۲۴ ساعته و بدون کمیسیون\n"
    "— انجام اکچنج برای تمامی ارزها در سراسر جهان\n"
    "— استفاده از روش‌های پرداخت متنوع\n"
    "— تسویه سریع و مطمئن\n"
    "— ارائه شرایط همکاری به صورت حرفه‌ای\n\n"
    f"برای دسترسی به بخش مورد نظر، کافی است از دکمه‌ها استفاده کنید و به‌راحتی گزینه مورد نظر خود را انتخاب نمایید{START_EMOJI_WHITE}"
)

START_CUSTOM_EMOJIS = {
    START_EMOJI_FOUR: START_EMOJI_FOUR_ID,
    START_EMOJI_TWO: START_EMOJI_TWO_ID,
    START_EMOJI_WHITE: START_EMOJI_WHITE_ID,
}

EXCHANGE_EMOJI_LIGHTNING = "⚡️"
EXCHANGE_EMOJI_LIGHTNING_ID = "5438539112070002676"
EXCHANGE_EMOJI_DOLLAR = "💲"
EXCHANGE_EMOJI_DOLLAR_ID = "5825845166740609304"
EXCHANGE_EMOJI_TWO = "2️⃣"
EXCHANGE_EMOJI_TWO_ID = "5825650965499353571"
EXCHANGE_EMOJI_FOUR = "4️⃣"
EXCHANGE_EMOJI_FOUR_ID = "5825833797962178495"
EXCHANGE_EMOJI_BLUE = "🔷"
EXCHANGE_EMOJI_BLUE_ID = "5436324579687543573"
EXCHANGE_EMOJI_ONE = "1️⃣"
EXCHANGE_EMOJI_ONE_ID = "5825503545041885943"
EXCHANGE_EMOJI_ZERO = "0️⃣"
EXCHANGE_EMOJI_ZERO_ID = "5828199637747505123"
EXCHANGE_EMOJI_FIVE = "5️⃣"
EXCHANGE_EMOJI_FIVE_ID = "5827851994504633831"
EXCHANGE_EMOJI_PLANE = "✈️"
EXCHANGE_EMOJI_PLANE_ID = "5877700484453634587"
EXCHANGE_EMOJI_CHAT = "💬"
EXCHANGE_EMOJI_CHAT_ID = "5443038326535759644"
EXCHANGE_EMOJI_LOCK = "🔒"
EXCHANGE_EMOJI_LOCK_ID = "5870704313440932932"
EXCHANGE_EMOJI_OUTBOX = "📤"
EXCHANGE_EMOJI_OUTBOX_ID = "5873225338984599714"

EXCHANGE_TEXT = (
    f"{EXCHANGE_EMOJI_LIGHTNING}{EXCHANGE_EMOJI_LIGHTNING}{EXCHANGE_EMOJI_LIGHTNING}{EXCHANGE_EMOJI_LIGHTNING}{EXCHANGE_EMOJI_LIGHTNING}\n\n"
    f"{EXCHANGE_EMOJI_DOLLAR}  {EXCHANGE_EMOJI_TWO}{EXCHANGE_EMOJI_FOUR} {EXCHANGE_EMOJI_DOLLAR}\n\n"
    "پلتفرمی که خرید روبل رو براتون راحت‌تر از همیشه کرده:\n\n"
    f"{EXCHANGE_EMOJI_BLUE} امکان خرید روبل به صورت ۲۴ ساعته، ۷ روز هفته\n"
    f"{EXCHANGE_EMOJI_BLUE} به جرأت یکی از بهترین نرخ‌های دسته یک بازار\n"
    f"{EXCHANGE_EMOJI_BLUE} بدون هیچ‌گونه کمیسیون\n"
    f"{EXCHANGE_EMOJI_BLUE} امکان اکچنج هر ارزی در سراسر جهان\n\n"
    f"{EXCHANGE_EMOJI_LIGHTNING} زمان تسویه:\n"
    f"از {EXCHANGE_EMOJI_FIVE} دقیقه تا {EXCHANGE_EMOJI_ZERO}{EXCHANGE_EMOJI_TWO}{EXCHANGE_EMOJI_ONE} دقیقه بعد از واریز\n\n"
    f"{EXCHANGE_EMOJI_LOCK} قابلیت امنیتی مهم:\n"
    "امکان برگشت کامل مبلغ در صورت نیاز\n\n"
    f"{EXCHANGE_EMOJI_OUTBOX} شرایط تسویه:\n"
    "انجام تراکنش با فیش‌های کوچک تا بزرگ\n"
    "همراه با قیش (بسته به انتخاب شما و هماهنگی با ادمین)\n\n"
    f"{EXCHANGE_EMOJI_LIGHTNING}{EXCHANGE_EMOJI_LIGHTNING}{EXCHANGE_EMOJI_LIGHTNING} {EXCHANGE_EMOJI_LIGHTNING}{EXCHANGE_EMOJI_LIGHTNING}\n\n"
    f"{EXCHANGE_EMOJI_PLANE} چنج کردن همین الان\n\n"
    f"@moreforsure {EXCHANGE_EMOJI_CHAT}"
)

EXCHANGE_CUSTOM_EMOJIS = {
    EXCHANGE_EMOJI_LIGHTNING: EXCHANGE_EMOJI_LIGHTNING_ID,
    EXCHANGE_EMOJI_DOLLAR: EXCHANGE_EMOJI_DOLLAR_ID,
    EXCHANGE_EMOJI_TWO: EXCHANGE_EMOJI_TWO_ID,
    EXCHANGE_EMOJI_FOUR: EXCHANGE_EMOJI_FOUR_ID,
    EXCHANGE_EMOJI_BLUE: EXCHANGE_EMOJI_BLUE_ID,
    EXCHANGE_EMOJI_ONE: EXCHANGE_EMOJI_ONE_ID,
    EXCHANGE_EMOJI_ZERO: EXCHANGE_EMOJI_ZERO_ID,
    EXCHANGE_EMOJI_FIVE: EXCHANGE_EMOJI_FIVE_ID,
    EXCHANGE_EMOJI_PLANE: EXCHANGE_EMOJI_PLANE_ID,
    EXCHANGE_EMOJI_CHAT: EXCHANGE_EMOJI_CHAT_ID,
    EXCHANGE_EMOJI_LOCK: EXCHANGE_EMOJI_LOCK_ID,
    EXCHANGE_EMOJI_OUTBOX: EXCHANGE_EMOJI_OUTBOX_ID,
}

PAYMENT_EMOJI_BANK_LEFT = "🏦"
PAYMENT_EMOJI_BANK_LEFT_ID = "5231278846656917684"
PAYMENT_EMOJI_BANK_RIGHT = "🏦"
PAYMENT_EMOJI_BANK_RIGHT_ID = "5231278846656917684"
PAYMENT_EMOJI_CARD_1 = "💳"
PAYMENT_EMOJI_CARD_1_ID = "5467562422292224310"
PAYMENT_EMOJI_CARD_2 = "💳"
PAYMENT_EMOJI_CARD_2_ID = "5467874537565618011"
PAYMENT_EMOJI_CARD_3 = "💳"
PAYMENT_EMOJI_CARD_3_ID = "5467882079528190808"
PAYMENT_EMOJI_CARD_4 = "💳"
PAYMENT_EMOJI_CARD_4_ID = "5188676005190996269"
PAYMENT_EMOJI_BLUE = "🔷"
PAYMENT_EMOJI_BLUE_ID = "5436324579687543573"
PAYMENT_EMOJI_PARTY = "🎉"
PAYMENT_EMOJI_PARTY_ID = "5461151367559141950"
PAYMENT_EMOJI_CHAT = "💬"
PAYMENT_EMOJI_CHAT_ID = "5443038326535759644"

PAYMENT_TEXT = (
    f"{PAYMENT_EMOJI_BANK_LEFT} متدهای پرداختی {PAYMENT_EMOJI_BANK_RIGHT}\n\n"
    "برای راحتی شما ، دو روش پرداخت در دسترسه:\n\n"
    f"  {PAYMENT_EMOJI_CARD_1} {PAYMENT_EMOJI_CARD_2} {PAYMENT_EMOJI_CARD_3} پرداخت از طریق کارت\n"
    f"{PAYMENT_EMOJI_CARD_4} پرداخت از طریق شماره تلفن\n\n"
    "بسته به شرایط و ترجیح خودتون، می‌تونید هر کدوم رو انتخاب کنید — هم با شماره کارت و هم با شماره تلفن امکان‌پذیره.\n\n"
    f"{PAYMENT_EMOJI_BLUE} نکته مهم:\n"
    f"در هر دو روش، کمیسیون پرداخت بر عهده صرافی هست و هیچ مبلغی از مشتری کسر نمیشه{PAYMENT_EMOJI_PARTY}\n\n"
    "ارتباط :\n"
    f"@moreforsure {PAYMENT_EMOJI_CHAT}"
)

PAYMENT_CUSTOM_EMOJI_OCCURRENCES = [
    (PAYMENT_EMOJI_BANK_LEFT, PAYMENT_EMOJI_BANK_LEFT_ID),
    (PAYMENT_EMOJI_BANK_RIGHT, PAYMENT_EMOJI_BANK_RIGHT_ID),
    (PAYMENT_EMOJI_CARD_1, PAYMENT_EMOJI_CARD_1_ID),
    (PAYMENT_EMOJI_CARD_2, PAYMENT_EMOJI_CARD_2_ID),
    (PAYMENT_EMOJI_CARD_3, PAYMENT_EMOJI_CARD_3_ID),
    (PAYMENT_EMOJI_CARD_4, PAYMENT_EMOJI_CARD_4_ID),
    (PAYMENT_EMOJI_BLUE, PAYMENT_EMOJI_BLUE_ID),
    (PAYMENT_EMOJI_PARTY, PAYMENT_EMOJI_PARTY_ID),
    (PAYMENT_EMOJI_CHAT, PAYMENT_EMOJI_CHAT_ID),
]

COOP_EMOJI_TWO = "2️⃣"
COOP_EMOJI_TWO_ID = "5825650965499353571"
COOP_EMOJI_FOUR = "4️⃣"
COOP_EMOJI_FOUR_ID = "5825833797962178495"
COOP_EMOJI_HANDSHAKE = "🤝"
COOP_EMOJI_HANDSHAKE_ID = "4994727097558631655"
COOP_EMOJI_BRIEFCASE = "💼"
COOP_EMOJI_BRIEFCASE_ID = "4915815315536872761"
COOP_EMOJI_FIRE = "🔥"
COOP_EMOJI_FIRE_ID = "4996775440476538067"
COOP_EMOJI_CHECK = "✅"
COOP_EMOJI_CHECK_ID = "4994583667125781937"
COOP_EMOJI_EXCLAMATION = "❗️"
COOP_EMOJI_EXCLAMATION_ID = "5066579877491115299"
COOP_EMOJI_CHAT = "💬"
COOP_EMOJI_CHAT_ID = "5443038326535759644"

COOPERATION_TEXT = (
    f"{COOP_EMOJI_TWO}{COOP_EMOJI_FOUR}\n"
    "امکان همکاری با صرافی برای تمامی\n"
    "افراد فراهم است؛\n"
    "چه افراد تازه‌کار و چه فعالان با تجربه در این حوزه.\n\n"
    f"{COOP_EMOJI_HANDSHAKE}ما در تمامی مراحل، از ابتدا تا پیشرفت، آموزش‌های لازم را در اختیار شما قرار می‌دهیم.\n"
    "صرفاً ما صرافی برای انجام چنج نیست، بلکه بستری برای یادگیری، متد هایی مختلف و توسعه مهارت و رشد بیزنس شماست.\n\n"
    f"{COOP_EMOJI_BRIEFCASE} شرایط همکاری:\n"
    "نرخ همکاری به صورت اختصاصی و بر اساس حجم فعالیت و سابقه کاری هر پارتنر تعیین می‌شود.\n\n"
    f"{COOP_EMOJI_FIRE} خدمات و امکانات برای پارتنرها:\n\n"
    f"{COOP_EMOJI_CHECK} پشتیبانی ۲۴ ساعته\n"
    f"{COOP_EMOJI_CHECK} پشتیبانی از تمامی حساب‌های بانکی ایران در تمام ساعات شبانه‌روز\n"
    f"{COOP_EMOJI_CHECK} امکان برداشت سود حاصل از معاملات به صورت آنی\n"
    f"{COOP_EMOJI_CHECK} ارائه نرخ‌های رقابتی در راستای توسعه کسب‌وکار شما\n"
    f"{COOP_EMOJI_CHECK} انجام تراکنش‌ها با بالاترین کیفیت پرداخت\n\n"
    f"{COOP_EMOJI_EXCLAMATION} در صورت نیاز، ارائه فیش‌های واریزی نیز امکان‌پذیر است.\n\n"
    "ارتباط :\n"
    f"@moreforsure{COOP_EMOJI_CHAT}"
)

COOPERATION_CUSTOM_EMOJIS = {
    COOP_EMOJI_TWO: COOP_EMOJI_TWO_ID,
    COOP_EMOJI_FOUR: COOP_EMOJI_FOUR_ID,
    COOP_EMOJI_HANDSHAKE: COOP_EMOJI_HANDSHAKE_ID,
    COOP_EMOJI_BRIEFCASE: COOP_EMOJI_BRIEFCASE_ID,
    COOP_EMOJI_FIRE: COOP_EMOJI_FIRE_ID,
    COOP_EMOJI_CHECK: COOP_EMOJI_CHECK_ID,
    COOP_EMOJI_EXCLAMATION: COOP_EMOJI_EXCLAMATION_ID,
    COOP_EMOJI_CHAT: COOP_EMOJI_CHAT_ID,
}

SUPPORT_EMOJI_PLANE = "✈️"
SUPPORT_EMOJI_PLANE_ID = "5877700484453634587"
SUPPORT_EMOJI_FIRE = "🔥"
SUPPORT_EMOJI_FIRE_ID = "5438624667818539113"
SUPPORT_EMOJI_KEYBOARD = "⌨️"
SUPPORT_EMOJI_KEYBOARD_ID = "5438500423004599348"
SUPPORT_EMOJI_STAR = "⭐️"
SUPPORT_EMOJI_STAR_ID = "5438354209432941042"
SUPPORT_EMOJI_CHAT = "💬"
SUPPORT_EMOJI_CHAT_ID = "5443038326535759644"

SUPPORT_TEXT = (
    f"پشتیبانی {SUPPORT_EMOJI_PLANE}\n\n"
    "تیم پشتیبانی ما به صورت ۲۴ ساعته و در تمام روزهای هفته همراه شماست.\n\n"
    "در هر مرحله از کار، از ثبت سفارش تا تسویه، می‌تونید روی ساپورت ما حساب کنید.\n"
    "پاسخگویی سریع، پیگیری دقیق و حل مشکل در کوتاه‌ترین زمان، جزو اولویت‌های ماست.\n\n"
    f"{SUPPORT_EMOJI_FIRE} پشتیبانی کامل برای تمامی تراکنش‌ها\n"
    f"{SUPPORT_EMOJI_KEYBOARD} پاسخگویی در سریع‌ترین زمان ممکن\n"
    f"{SUPPORT_EMOJI_STAR} همراه شما در تمام مراحل کار\n\n"
    "در صورت داشتن هرگونه سوال یا نیاز به راهنمایی، از طریق بخش پشتیبانی با ما در ارتباط باشید\n"
    f"@moreforsure{SUPPORT_EMOJI_CHAT}"
)

SUPPORT_CUSTOM_EMOJIS = {
    SUPPORT_EMOJI_PLANE: SUPPORT_EMOJI_PLANE_ID,
    SUPPORT_EMOJI_FIRE: SUPPORT_EMOJI_FIRE_ID,
    SUPPORT_EMOJI_KEYBOARD: SUPPORT_EMOJI_KEYBOARD_ID,
    SUPPORT_EMOJI_STAR: SUPPORT_EMOJI_STAR_ID,
    SUPPORT_EMOJI_CHAT: SUPPORT_EMOJI_CHAT_ID,
}

MENU_CONTENT = {
    "exchange": {
        "image": "1.jpg",
        "text": EXCHANGE_TEXT,
        "entities_map": EXCHANGE_CUSTOM_EMOJIS,
    },
    "payment_methods": {
        "image": "2.jpg",
        "text": PAYMENT_TEXT,
    },
    "cooperation": {
        "image": "3.jpg",
        "text": COOPERATION_TEXT,
        "entities_map": COOPERATION_CUSTOM_EMOJIS,
    },
    "support": {
        "image": "4.jpg",
        "text": SUPPORT_TEXT,
        "entities_map": SUPPORT_CUSTOM_EMOJIS,
    },
}


def main_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="1- میخوام چنج کنم❕", callback_data="exchange")],
            [InlineKeyboardButton(text="2-متد هایی پرداختی💳", callback_data="payment_methods")],
            [InlineKeyboardButton(text="3-همکاری با صرافی🤝🏻", callback_data="cooperation")],
            [InlineKeyboardButton(text="4- پشتیبانی🎧", callback_data="support")],
        ]
    )


def back_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=BACK_TEXT, callback_data="back_to_menu")],
        ]
    )


def get_start_image_path() -> Path | None:
    for file_name in START_IMAGE_CANDIDATES:
        image_path = BASE_DIR / file_name
        if image_path.is_file():
            return image_path
    return None


def utf16_len(text: str) -> int:
    return len(text.encode("utf-16-le")) // 2


def build_custom_emoji_entities(text: str, emoji_map: dict[str, str]) -> list[MessageEntity]:
    entities: list[MessageEntity] = []
    for marker, emoji_id in emoji_map.items():
        search_from = 0
        while True:
            index = text.find(marker, search_from)
            if index == -1:
                break
            entities.append(
                MessageEntity(
                    type="custom_emoji",
                    offset=utf16_len(text[:index]),
                    length=utf16_len(marker),
                    custom_emoji_id=emoji_id,
                )
            )
            search_from = index + len(marker)
    return sorted(entities, key=lambda entity: entity.offset)


def build_custom_emoji_entities_by_occurrence(
    text: str,
    occurrences: list[tuple[str, str]],
) -> list[MessageEntity]:
    entities: list[MessageEntity] = []
    search_from = 0
    for marker, emoji_id in occurrences:
        index = text.find(marker, search_from)
        if index == -1:
            continue
        entities.append(
            MessageEntity(
                type="custom_emoji",
                offset=utf16_len(text[:index]),
                length=utf16_len(marker),
                custom_emoji_id=emoji_id,
            )
        )
        search_from = index + len(marker)
    return entities


START_ENTITIES = build_custom_emoji_entities(START_TEXT, START_CUSTOM_EMOJIS)
EXCHANGE_ENTITIES = build_custom_emoji_entities(EXCHANGE_TEXT, EXCHANGE_CUSTOM_EMOJIS)
PAYMENT_ENTITIES = build_custom_emoji_entities_by_occurrence(
    PAYMENT_TEXT,
    PAYMENT_CUSTOM_EMOJI_OCCURRENCES,
)
COOPERATION_ENTITIES = build_custom_emoji_entities(COOPERATION_TEXT, COOPERATION_CUSTOM_EMOJIS)
SUPPORT_ENTITIES = build_custom_emoji_entities(SUPPORT_TEXT, SUPPORT_CUSTOM_EMOJIS)


def build_photo_media(
    image_path: Path,
    caption: str,
    caption_entities: list[MessageEntity] | None = None,
) -> InputMediaPhoto:
    return InputMediaPhoto(
        media=FSInputFile(image_path),
        caption=caption,
        caption_entities=caption_entities,
    )


async def show_main_menu(message: Message) -> None:
    image_path = get_start_image_path()
    if image_path is None:
        await message.answer(
            f"{START_TEXT}\n\n[Start image not found in project folder]",
            entities=START_ENTITIES,
            reply_markup=main_menu(),
        )
        return

    await message.answer_photo(
        photo=FSInputFile(image_path),
        caption=START_TEXT,
        caption_entities=START_ENTITIES,
        reply_markup=main_menu(),
    )


async def edit_to_content(
    message: Message,
    image_name: str,
    text: str,
    reply_markup: InlineKeyboardMarkup,
    caption_entities: list[MessageEntity] | None = None,
) -> None:
    image_path = BASE_DIR / image_name
    if image_path.is_file():
        await message.edit_media(
            media=build_photo_media(image_path, text, caption_entities=caption_entities),
            reply_markup=reply_markup,
        )
        return

    await message.edit_caption(
        caption=f"{text}\n\n[Image not found: {image_name}]",
        caption_entities=caption_entities,
        reply_markup=reply_markup,
    )


async def start_handler(message: Message) -> None:
    await show_main_menu(message)


async def menu_callback_handler(callback: CallbackQuery) -> None:
    if callback.message is None:
        await callback.answer()
        return

    data = callback.data

    if data in MENU_CONTENT:
        content = MENU_CONTENT[data]
        await callback.answer()
        entities_map = {
            "exchange": EXCHANGE_ENTITIES,
            "payment_methods": PAYMENT_ENTITIES,
            "cooperation": COOPERATION_ENTITIES,
            "support": SUPPORT_ENTITIES,
        }
        await edit_to_content(
            callback.message,
            content["image"],
            content["text"],
            back_menu(),
            caption_entities=entities_map.get(data),
        )
        return

    if data == "back_to_menu":
        image_path = get_start_image_path()
        await callback.answer()
        if image_path is None:
            await callback.message.edit_caption(
                caption=f"{START_TEXT}\n\n[Start image not found in project folder]",
                caption_entities=START_ENTITIES,
                reply_markup=main_menu(),
            )
            return
        await callback.message.edit_media(
            media=build_photo_media(image_path, START_TEXT, caption_entities=START_ENTITIES),
            reply_markup=main_menu(),
        )
        return

    await callback.answer("این بخش به‌زودی تکمیل می‌شود.", show_alert=False)


async def main() -> None:
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    await bot.set_my_description(description=BOT_DESCRIPTION)
    await bot.set_my_short_description(short_description=BOT_SHORT_DESCRIPTION)

    dp.message.register(start_handler, CommandStart())
    dp.callback_query.register(
        menu_callback_handler,
        F.data.in_(
            {
                "exchange",
                "payment_methods",
                "cooperation",
                "support",
                "back_to_menu",
            }
        ),
    )

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
