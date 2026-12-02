# مكتبة smbus2 للغة APL

ناقل I2C. كلمات عربية للغة APL تلف حزمة Python الحقيقية `smbus2`.

## التثبيت

```
عمار مكتبة تحميل smbus2
```

أو من داخل مشروعك:

```apl
استورد smbus2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `smbus2`، فلازم تكون متسطبة:

```
pip install smbus2
```

## الكلمات اللي بتضيفها

**72 عنصراً عربياً** (الدوال: 28، الثوابت: 44).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك` | `smbus2.smbus2.I2cFunc` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس` | `smbus2.smbus2.SMBus` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_أغلق` | `smbus2.smbus2.SMBus.close` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_افتح` | `smbus2.smbus2.SMBus.open` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_اقرأ_بلوك_بيانات` | `smbus2.smbus2.SMBus.read_block_data` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_اقرأ_بيت` | `smbus2.smbus2.SMBus.read_byte` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_اقرأ_بيت_بيانات` | `smbus2.smbus2.SMBus.read_byte_data` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_اقرأ_كلمة_بيانات` | `smbus2.smbus2.SMBus.read_word_data` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_اقرأ_ي_2_ك_بلوك_بيانات` | `smbus2.smbus2.SMBus.read_i2c_block_data` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_اكتب_بلوك_بيانات` | `smbus2.smbus2.SMBus.write_block_data` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_اكتب_بيت` | `smbus2.smbus2.SMBus.write_byte` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_اكتب_بيت_بيانات` | `smbus2.smbus2.SMBus.write_byte_data` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_اكتب_كلمة_بيانات` | `smbus2.smbus2.SMBus.write_word_data` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_اكتب_كويك` | `smbus2.smbus2.SMBus.write_quick` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_اكتب_ي_2_ك_بلوك_بيانات` | `smbus2.smbus2.SMBus.write_i2c_block_data` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_بروسيس_استدعاء` | `smbus2.smbus2.SMBus.process_call` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_بلوك_بروسيس_استدعاء` | `smbus2.smbus2.SMBus.block_process_call` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_ي_2_ك_ردور` | `smbus2.smbus2.SMBus.i2c_rdwr` | دالة |
| `إس_إم_باص2_سمبوس_2_SM_بوس_ينابل_بيك` | `smbus2.smbus2.SMBus.enable_pec` | دالة |
| `إس_إم_باص2_سمبوس_2_اتحاد_ي_2_ك_سمبوس_بيانات` | `smbus2.smbus2.union_i2c_smbus_data` | دالة |
| `إس_إم_باص2_سمبوس_2_ي_2_ك_ردور_يوكتل_بيانات` | `smbus2.smbus2.i2c_rdwr_ioctl_data` | دالة |
| `إس_إم_باص2_سمبوس_2_ي_2_ك_ردور_يوكتل_بيانات_إنشاء` | `smbus2.smbus2.i2c_rdwr_ioctl_data.create` | دالة |
| `إس_إم_باص2_سمبوس_2_ي_2_ك_سمبوس_بيانات` | `smbus2.smbus2.i2c_smbus_data` | دالة |
| `إس_إم_باص2_سمبوس_2_ي_2_ك_سمبوس_يوكتل_بيانات` | `smbus2.smbus2.i2c_smbus_ioctl_data` | دالة |
| `إس_إم_باص2_سمبوس_2_ي_2_ك_سمبوس_يوكتل_بيانات_إنشاء` | `smbus2.smbus2.i2c_smbus_ioctl_data.create` | دالة |
| `إس_إم_باص2_سمبوس_2_ي_2_ك_مسج` | `smbus2.smbus2.i2c_msg` | دالة |
| `إس_إم_باص2_سمبوس_2_ي_2_ك_مسج_اقرأ` | `smbus2.smbus2.i2c_msg.read` | دالة |
| `إس_إم_باص2_سمبوس_2_ي_2_ك_مسج_اكتب` | `smbus2.smbus2.i2c_msg.write` | دالة |
| `إس_إم_باص2_سمبوس_2_I2C_FUNCS` | `smbus2.smbus2.I2C_FUNCS` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_M_RD` | `smbus2.smbus2.I2C_M_RD` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_PEC` | `smbus2.smbus2.I2C_PEC` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_RDWR` | `smbus2.smbus2.I2C_RDWR` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_SLAVE` | `smbus2.smbus2.I2C_SLAVE` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_SLAVE_FORCE` | `smbus2.smbus2.I2C_SLAVE_FORCE` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_SMBUS` | `smbus2.smbus2.I2C_SMBUS` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_SMBUS_BLOCK_DATA` | `smbus2.smbus2.I2C_SMBUS_BLOCK_DATA` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_SMBUS_BLOCK_MAX` | `smbus2.smbus2.I2C_SMBUS_BLOCK_MAX` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_SMBUS_BLOCK_PROC_CALL` | `smbus2.smbus2.I2C_SMBUS_BLOCK_PROC_CALL` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_SMBUS_BYTE` | `smbus2.smbus2.I2C_SMBUS_BYTE` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_SMBUS_BYTE_DATA` | `smbus2.smbus2.I2C_SMBUS_BYTE_DATA` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_SMBUS_I2C_BLOCK_DATA` | `smbus2.smbus2.I2C_SMBUS_I2C_BLOCK_DATA` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_SMBUS_PROC_CALL` | `smbus2.smbus2.I2C_SMBUS_PROC_CALL` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_SMBUS_QUICK` | `smbus2.smbus2.I2C_SMBUS_QUICK` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_SMBUS_READ` | `smbus2.smbus2.I2C_SMBUS_READ` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_SMBUS_WORD_DATA` | `smbus2.smbus2.I2C_SMBUS_WORD_DATA` | ثابت |
| `إس_إم_باص2_سمبوس_2_I2C_SMBUS_WRITE` | `smbus2.smbus2.I2C_SMBUS_WRITE` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_ADDR_10BIT` | `smbus2.smbus2.I2cFunc.ADDR_10BIT` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_I2C` | `smbus2.smbus2.I2cFunc.I2C` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SLAVE` | `smbus2.smbus2.I2cFunc.SLAVE` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_BLOCK_DATA` | `smbus2.smbus2.I2cFunc.SMBUS_BLOCK_DATA` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_BLOCK_PROC_CALL` | `smbus2.smbus2.I2cFunc.SMBUS_BLOCK_PROC_CALL` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_BYTE` | `smbus2.smbus2.I2cFunc.SMBUS_BYTE` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_BYTE_DATA` | `smbus2.smbus2.I2cFunc.SMBUS_BYTE_DATA` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_EMUL` | `smbus2.smbus2.I2cFunc.SMBUS_EMUL` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_HOST_نوتيفي` | `smbus2.smbus2.I2cFunc.SMBUS_HOST_NOTIFY` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_I2C_BLOCK` | `smbus2.smbus2.I2cFunc.SMBUS_I2C_BLOCK` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_PEC` | `smbus2.smbus2.I2cFunc.SMBUS_PEC` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_PROC_CALL` | `smbus2.smbus2.I2cFunc.SMBUS_PROC_CALL` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_QUICK` | `smbus2.smbus2.I2cFunc.SMBUS_QUICK` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_READ_BLOCK_DATA` | `smbus2.smbus2.I2cFunc.SMBUS_READ_BLOCK_DATA` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_READ_BYTE` | `smbus2.smbus2.I2cFunc.SMBUS_READ_BYTE` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_READ_BYTE_DATA` | `smbus2.smbus2.I2cFunc.SMBUS_READ_BYTE_DATA` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_READ_I2C_BLOCK` | `smbus2.smbus2.I2cFunc.SMBUS_READ_I2C_BLOCK` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_READ_WORD_DATA` | `smbus2.smbus2.I2cFunc.SMBUS_READ_WORD_DATA` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_WORD_DATA` | `smbus2.smbus2.I2cFunc.SMBUS_WORD_DATA` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_WRITE_BLOCK_DATA` | `smbus2.smbus2.I2cFunc.SMBUS_WRITE_BLOCK_DATA` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_WRITE_BYTE` | `smbus2.smbus2.I2cFunc.SMBUS_WRITE_BYTE` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_WRITE_BYTE_DATA` | `smbus2.smbus2.I2cFunc.SMBUS_WRITE_BYTE_DATA` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_WRITE_I2C_BLOCK` | `smbus2.smbus2.I2cFunc.SMBUS_WRITE_I2C_BLOCK` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_SMBUS_WRITE_WORD_DATA` | `smbus2.smbus2.I2cFunc.SMBUS_WRITE_WORD_DATA` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_بروتوكول_مانجلينج` | `smbus2.smbus2.I2cFunc.PROTOCOL_MANGLING` | ثابت |
| `إس_إم_باص2_سمبوس_2_I_2_ك_فونك_نوستارت` | `smbus2.smbus2.I2cFunc.NOSTART` | ثابت |
