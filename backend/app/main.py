# نقطة دخول FastAPI؛ تُسجل فيها موجهات auth وsessions تحت البادئة /auth.
# المسارات العامة الخمسة: POST /auth/signup وPOST /auth/signin وGET /auth/me،
# إضافةً إلى POST /auth/signout وGET /auth/validate.
# مثال: عند تشغيل Backend يبدأ الطلب من تطبيق FastAPI ثم يُوجَّه إلى الموجه المناسب؛ مثلاً POST /auth/signin.
