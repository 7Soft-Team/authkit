// ينسق عمليات signup وsignin وme وsignout وvalidate عبر API client؛
// تقابلها المسارات POST /auth/signup وPOST /auth/signin وGET /auth/me،
// وPOST /auth/signout وGET /auth/validate على الترتيب.
// مثال: يستدعي التطبيق signin؛ تنسق الخدمة إرسال الطلب إلى POST /auth/signin ومعالجة النتيجة.