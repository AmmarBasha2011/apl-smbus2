"""مولّد تلقائياً — مكتبة smbus2 لـ APL.

ناقل I2C.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية smbus2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SMBUS2_FUNCS = {
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك": "smbus2.smbus2.I2cFunc",
    "إس_إم_باص2_سمبوس_2_SM_بوس": "smbus2.smbus2.SMBus",
    "إس_إم_باص2_سمبوس_2_SM_بوس_أغلق": "smbus2.smbus2.SMBus.close",
    "إس_إم_باص2_سمبوس_2_SM_بوس_افتح": "smbus2.smbus2.SMBus.open",
    "إس_إم_باص2_سمبوس_2_SM_بوس_اقرأ_بلوك_بيانات": "smbus2.smbus2.SMBus.read_block_data",
    "إس_إم_باص2_سمبوس_2_SM_بوس_اقرأ_بيت": "smbus2.smbus2.SMBus.read_byte",
    "إس_إم_باص2_سمبوس_2_SM_بوس_اقرأ_بيت_بيانات": "smbus2.smbus2.SMBus.read_byte_data",
    "إس_إم_باص2_سمبوس_2_SM_بوس_اقرأ_كلمة_بيانات": "smbus2.smbus2.SMBus.read_word_data",
    "إس_إم_باص2_سمبوس_2_SM_بوس_اقرأ_ي_2_ك_بلوك_بيانات": "smbus2.smbus2.SMBus.read_i2c_block_data",
    "إس_إم_باص2_سمبوس_2_SM_بوس_اكتب_بلوك_بيانات": "smbus2.smbus2.SMBus.write_block_data",
    "إس_إم_باص2_سمبوس_2_SM_بوس_اكتب_بيت": "smbus2.smbus2.SMBus.write_byte",
    "إس_إم_باص2_سمبوس_2_SM_بوس_اكتب_بيت_بيانات": "smbus2.smbus2.SMBus.write_byte_data",
    "إس_إم_باص2_سمبوس_2_SM_بوس_اكتب_كلمة_بيانات": "smbus2.smbus2.SMBus.write_word_data",
    "إس_إم_باص2_سمبوس_2_SM_بوس_اكتب_كويك": "smbus2.smbus2.SMBus.write_quick",
    "إس_إم_باص2_سمبوس_2_SM_بوس_اكتب_ي_2_ك_بلوك_بيانات": "smbus2.smbus2.SMBus.write_i2c_block_data",
    "إس_إم_باص2_سمبوس_2_SM_بوس_بروسيس_استدعاء": "smbus2.smbus2.SMBus.process_call",
    "إس_إم_باص2_سمبوس_2_SM_بوس_بلوك_بروسيس_استدعاء": "smbus2.smbus2.SMBus.block_process_call",
    "إس_إم_باص2_سمبوس_2_SM_بوس_ي_2_ك_ردور": "smbus2.smbus2.SMBus.i2c_rdwr",
    "إس_إم_باص2_سمبوس_2_SM_بوس_ينابل_بيك": "smbus2.smbus2.SMBus.enable_pec",
    "إس_إم_باص2_سمبوس_2_اتحاد_ي_2_ك_سمبوس_بيانات": "smbus2.smbus2.union_i2c_smbus_data",
    "إس_إم_باص2_سمبوس_2_ي_2_ك_ردور_يوكتل_بيانات": "smbus2.smbus2.i2c_rdwr_ioctl_data",
    "إس_إم_باص2_سمبوس_2_ي_2_ك_ردور_يوكتل_بيانات_إنشاء": "smbus2.smbus2.i2c_rdwr_ioctl_data.create",
    "إس_إم_باص2_سمبوس_2_ي_2_ك_سمبوس_بيانات": "smbus2.smbus2.i2c_smbus_data",
    "إس_إم_باص2_سمبوس_2_ي_2_ك_سمبوس_يوكتل_بيانات": "smbus2.smbus2.i2c_smbus_ioctl_data",
    "إس_إم_باص2_سمبوس_2_ي_2_ك_سمبوس_يوكتل_بيانات_إنشاء": "smbus2.smbus2.i2c_smbus_ioctl_data.create",
    "إس_إم_باص2_سمبوس_2_ي_2_ك_مسج": "smbus2.smbus2.i2c_msg",
    "إس_إم_باص2_سمبوس_2_ي_2_ك_مسج_اقرأ": "smbus2.smbus2.i2c_msg.read",
    "إس_إم_باص2_سمبوس_2_ي_2_ك_مسج_اكتب": "smbus2.smbus2.i2c_msg.write",
}

SMBUS2_CONSTS = {
    "إس_إم_باص2_سمبوس_2_I2C_FUNCS": "smbus2.smbus2.I2C_FUNCS",
    "إس_إم_باص2_سمبوس_2_I2C_M_RD": "smbus2.smbus2.I2C_M_RD",
    "إس_إم_باص2_سمبوس_2_I2C_PEC": "smbus2.smbus2.I2C_PEC",
    "إس_إم_باص2_سمبوس_2_I2C_RDWR": "smbus2.smbus2.I2C_RDWR",
    "إس_إم_باص2_سمبوس_2_I2C_SLAVE": "smbus2.smbus2.I2C_SLAVE",
    "إس_إم_باص2_سمبوس_2_I2C_SLAVE_FORCE": "smbus2.smbus2.I2C_SLAVE_FORCE",
    "إس_إم_باص2_سمبوس_2_I2C_SMBUS": "smbus2.smbus2.I2C_SMBUS",
    "إس_إم_باص2_سمبوس_2_I2C_SMBUS_BLOCK_DATA": "smbus2.smbus2.I2C_SMBUS_BLOCK_DATA",
    "إس_إم_باص2_سمبوس_2_I2C_SMBUS_BLOCK_MAX": "smbus2.smbus2.I2C_SMBUS_BLOCK_MAX",
    "إس_إم_باص2_سمبوس_2_I2C_SMBUS_BLOCK_PROC_CALL": "smbus2.smbus2.I2C_SMBUS_BLOCK_PROC_CALL",
    "إس_إم_باص2_سمبوس_2_I2C_SMBUS_BYTE": "smbus2.smbus2.I2C_SMBUS_BYTE",
    "إس_إم_باص2_سمبوس_2_I2C_SMBUS_BYTE_DATA": "smbus2.smbus2.I2C_SMBUS_BYTE_DATA",
    "إس_إم_باص2_سمبوس_2_I2C_SMBUS_I2C_BLOCK_DATA": "smbus2.smbus2.I2C_SMBUS_I2C_BLOCK_DATA",
    "إس_إم_باص2_سمبوس_2_I2C_SMBUS_PROC_CALL": "smbus2.smbus2.I2C_SMBUS_PROC_CALL",
    "إس_إم_باص2_سمبوس_2_I2C_SMBUS_QUICK": "smbus2.smbus2.I2C_SMBUS_QUICK",
    "إس_إم_باص2_سمبوس_2_I2C_SMBUS_READ": "smbus2.smbus2.I2C_SMBUS_READ",
    "إس_إم_باص2_سمبوس_2_I2C_SMBUS_WORD_DATA": "smbus2.smbus2.I2C_SMBUS_WORD_DATA",
    "إس_إم_باص2_سمبوس_2_I2C_SMBUS_WRITE": "smbus2.smbus2.I2C_SMBUS_WRITE",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_ADDR_10BIT": "smbus2.smbus2.I2cFunc.ADDR_10BIT",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_I2C": "smbus2.smbus2.I2cFunc.I2C",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SLAVE": "smbus2.smbus2.I2cFunc.SLAVE",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_BLOCK_DATA": "smbus2.smbus2.I2cFunc.SMBUS_BLOCK_DATA",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_BLOCK_PROC_CALL": "smbus2.smbus2.I2cFunc.SMBUS_BLOCK_PROC_CALL",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_BYTE": "smbus2.smbus2.I2cFunc.SMBUS_BYTE",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_BYTE_DATA": "smbus2.smbus2.I2cFunc.SMBUS_BYTE_DATA",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_EMUL": "smbus2.smbus2.I2cFunc.SMBUS_EMUL",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_HOST_نوتيفي": "smbus2.smbus2.I2cFunc.SMBUS_HOST_NOTIFY",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_I2C_BLOCK": "smbus2.smbus2.I2cFunc.SMBUS_I2C_BLOCK",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_PEC": "smbus2.smbus2.I2cFunc.SMBUS_PEC",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_PROC_CALL": "smbus2.smbus2.I2cFunc.SMBUS_PROC_CALL",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_QUICK": "smbus2.smbus2.I2cFunc.SMBUS_QUICK",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_READ_BLOCK_DATA": "smbus2.smbus2.I2cFunc.SMBUS_READ_BLOCK_DATA",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_READ_BYTE": "smbus2.smbus2.I2cFunc.SMBUS_READ_BYTE",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_READ_BYTE_DATA": "smbus2.smbus2.I2cFunc.SMBUS_READ_BYTE_DATA",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_READ_I2C_BLOCK": "smbus2.smbus2.I2cFunc.SMBUS_READ_I2C_BLOCK",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_READ_WORD_DATA": "smbus2.smbus2.I2cFunc.SMBUS_READ_WORD_DATA",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_WORD_DATA": "smbus2.smbus2.I2cFunc.SMBUS_WORD_DATA",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_WRITE_BLOCK_DATA": "smbus2.smbus2.I2cFunc.SMBUS_WRITE_BLOCK_DATA",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_WRITE_BYTE": "smbus2.smbus2.I2cFunc.SMBUS_WRITE_BYTE",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_WRITE_BYTE_DATA": "smbus2.smbus2.I2cFunc.SMBUS_WRITE_BYTE_DATA",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_WRITE_I2C_BLOCK": "smbus2.smbus2.I2cFunc.SMBUS_WRITE_I2C_BLOCK",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_WRITE_WORD_DATA": "smbus2.smbus2.I2cFunc.SMBUS_WRITE_WORD_DATA",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_بروتوكول_مانجلينج": "smbus2.smbus2.I2cFunc.PROTOCOL_MANGLING",
    "إس_إم_باص2_سمبوس_2_I_2_ك_فونك_نوستارت": "smbus2.smbus2.I2cFunc.NOSTART",
}

IMPORT_MODULES = ['smbus2', 'smbus2.smbus2']
IMPORT_CHECK = r"(?<![\w.])(?:smbus2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SMBUS2_HELP = [
    "# smbus2 - ناقل I2C",
]

_SMBUS2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _smbus2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SMBUS2_CONSTS:
        return SMBUS2_CONSTS[word]
    if word in SMBUS2_FUNCS:
        return SMBUS2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SMBUS2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SMBUS2_TOKEN.sub(_smbus2_replace, text)
