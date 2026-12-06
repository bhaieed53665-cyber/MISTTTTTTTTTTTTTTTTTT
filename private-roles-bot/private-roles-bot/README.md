# بوت اشتراكات الرتب الخاصة

discord.py + PostgreSQL، جاهز للتشغيل على Railway.

## الأوامر (للإدارة)
- `/add_sub member role duration [custom_days]` — يعطي الشخص الرتبة اللي تختارها لمدة محددة (الرتبة الوحدة لشخص وحد بنفس الوقت)
- `/renew_sub member duration [custom_days]` — يضيف المدة على المتبقي
- `/roles_panel` — يرسل لوحة التعديل (صورة + أزرار) بالروم الحالي. اللوحة وحدة لكل المشتركين، وكل واحد يعدل على رتبته هو فقط
- `/current_sub` — الاشتراكات الفعالة

## Variables على Railway
| المتغير | مطلوب | الوصف |
|---|---|---|
| `DISCORD_TOKEN` | ✅ | توكن البوت |
| `DATABASE_URL` | ✅ | من خدمة PostgreSQL في Railway (Reference Variable) |
| `GUILD_ID` | ✅ | ايدي السيرفر |
| `LOG_CHANNEL_ID` | | روم لوق الاشتراكات |
| `VOICE_CATEGORY_ID` | | كاتيجوري الرومات الصوتية الخاصة |
| `STAFF_ROLE_IDS` | | ايديهات رتب (مفصولة بفاصلة) تقدر تستخدم الأوامر غير الأدمن |
| `BANNED_WORDS` | | كلمات ممنوعة بأسماء الرتب (مفصولة بفاصلة) |

## إعدادات في Developer Portal
فعّل **Server Members Intent** و **Message Content Intent**.

## صلاحيات البوت
Manage Roles, Manage Channels, Manage Messages, Move/Mute Members, Send Messages, Embed Links, Attach Files.
ورتبة البوت لازم تكون **فوق** الرتب الخاصة.

## عند الانتهاء
البوت يشيل الرتبة من المشترك ومن كل اللي أضافهم، يحذف الروم الصوتي، يرجّع اسم الرتبة الأصلي ويشيل الأيقونة (إذا ما كانت موجودة قبل الاشتراك)، والرتبة نفسها تضل بالسيرفر.
