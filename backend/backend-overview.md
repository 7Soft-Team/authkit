# Backend

يحتوي هذا المجلد على هيكل Backend ضمن Three-Tier Architecture.

## Business Logic Layer

توجد واجهات FastAPI وقواعد الأعمال في `app/`، وتفاصيل نقاط النهاية وتعليقات توزيعها في:

- `app/api/endpoints/auth.py`: التسجيل وتسجيل الدخول والمستخدم الحالي.
- `app/api/endpoints/sessions.py`: إنهاء الجلسة والتحقق من صلاحيتها.

المسارات العامة الخمسة موضحة في [وثيقة المعمارية](../docs/architecture/three-tier-architecture.md).

## Data Access Layer

- `database/`: إعداد الاتصال بقاعدة SQLite والأساس المشترك.
- `models/`: تمثيل جدولي Users وSessions.
- `repositories/`: عمليات الوصول إلى بيانات المستخدمين والجلسات.

وفق [قاموس البيانات](../docs/design/data_dictionary/database_data_dictionary.md)، الصلاحية الإدارية هي الحقل `Users.is_admin` وليست كياناً أو جدولاً مستقلاً؛ لذلك لا توجد ملفات Admin model أو repository منفصلة.
