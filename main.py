
import asyncio
import sys
import logging

# ==========================================
# PYTHON 3.14 EVENT LOOP COMPATIBILITY
# Initialize the event loop BEFORE importing
# Pyrogram or any modules that depend on it.
# ==========================================

try:
    asyncio.get_event_loop()
except RuntimeError:
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

# ==========================================
# IMPORT ORIGINAL BOT MODULES
# ==========================================

from bot import Bot, web_app
from pyrogram import compose
from config import (
    SESSION,
    WORKERS,
    DB_CHANNEL,
    FSUBS,
    TOKEN,
    ADMINS,
    MESSAGES,
    AUTO_DEL,
    DB_URI,
    DB_NAME,
    API_ID,
    API_HASH,
    PROTECT,
    DISABLE_BTN,
)

# ==========================================
# LOGGING
# ==========================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)]
)

logger = logging.getLogger(__name__)

# ==========================================
# BOT STARTUP
# Original application workflow preserved
# ==========================================

async def main():
    app = []

    logger.info("Initializing FileStore-Yato bot...")

    app.append(
        Bot(
            SESSION,
            WORKERS,
            DB_CHANNEL,
            FSUBS,
            TOKEN,
            ADMINS,
            MESSAGES,
            AUTO_DEL,
            DB_URI,
            DB_NAME,
            API_ID,
            API_HASH,
            PROTECT,
            DISABLE_BTN
        )
    )

    logger.info("Starting bot and web server...")

    await compose(app)


# ==========================================
# APPLICATION RUNNER
# ==========================================

async def runner():
    await asyncio.gather(
        main(),
        web_app()
    )


# ==========================================
# ENTRY POINT
# ==========================================

if __name__ == "__main__":
    try:
        asyncio.run(runner())

    except KeyboardInterrupt:
        logger.info("Bot stopped manually.")

    except Exception:
        logger.exception("Bot startup failed.")
        raise
