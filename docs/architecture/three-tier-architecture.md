<div dir="rtl" align="right">

# المعمارية ثلاثية الطبقات (Three-Tier Architecture)

## الغرض والنطاق

يشرح هذا المستند توزيع المسؤوليات ومسارات الاتصال في AuthKit، ويربط المعمارية بمواقع المجلدات والملفات في المستودع. وهو مخصص للبنية المعمارية والتنفيذ المستقبلي؛ أما متطلبات النظام والكيانات وتفاصيل العمليات فتظل موثقة في مستندات التحليل والتصميم القائمة.

تتكون المعمارية من ثلاث طبقات:

1. **Presentation Layer:** واجهات التطبيق ومكونات العرض وعميل SDK الذي يتواصل مع API.
2. **Business Logic Layer:** واجهات Backend ومنطق المصادقة وإدارة الهوية والجلسات.
3. **Data Access Layer:** نماذج البيانات وعمليات المستودعات والاتصال بقاعدة SQLite.

## مواقع الطبقات ومسؤولياتها

تعرض القوائم التالية مواقع الملفات ومسؤولياتها في المعمارية. وجود ملف هيكلي لا يعني أن منطق تنفيذه مكتمل.

### Presentation Layer

تتكون من تطبيق Flutter التجريبي ومكتبة Authentication SDK:

- `demo_app/lib/main.dart`: نقطة دخول التطبيق.
- `demo_app/lib/screens/login_screen.dart`, `signup_screen.dart`, `home_screen.dart`: شاشات تسجيل الدخول والتسجيل والصفحة الرئيسية.
- `demo_app/lib/widgets/custom_button.dart`, `custom_text_field.dart`: عناصر واجهة مشتركة.
- `demo_app/lib/services/auth_service.dart`: وسيط واجهة التطبيق مع وظائف المصادقة التي يوفرها SDK.
- `demo_app/assets/`: موارد التطبيق المرئية.
- `demo_app/test/`: اختبارات التطبيق.
- `demo_app/pubspec.yaml` و`demo_app/demo-app-guide.md`: إعدادات التطبيق وتعريفه.
- `authentication_sdk/lib/authentication_sdk.dart`: واجهة المكتبة العامة.
- `authentication_sdk/lib/src/client/api_client.dart`: الاتصال بـ Backend API.
- `authentication_sdk/lib/src/services/auth_service.dart`: عمليات المصادقة المتاحة للتطبيقات.
- `authentication_sdk/lib/src/models/user.dart`, `auth_response.dart`, `session.dart`: نماذج المستخدم والاستجابة والجلسة.
- `authentication_sdk/lib/src/storage/token_storage.dart`: تخزين بيانات الرمز محلياً.
- `authentication_sdk/lib/src/exceptions/auth_exception.dart`: نوع أخطاء SDK.
- `authentication_sdk/test/`: اختبارات المكتبة.
- `authentication_sdk/pubspec.yaml` و`authentication_sdk/authentication-sdk-guide.md`: إعدادات المكتبة وتعريفها.

### Business Logic Layer

تقع في `backend/app/`، وتستقبل طلبات REST API وتتحقق منها ثم تنفذ قواعد المصادقة والهوية والجلسات. يضم الهيكل المستهدف:

- `backend/app/main.py` و`backend/app/dependencies.py`: تهيئة تطبيق FastAPI واعتماديات الطلبات.
- `backend/app/api/endpoints/auth.py` و`sessions.py`: نقاط نهاية المصادقة والجلسات.
- `backend/app/core/config.py`, `security.py`, `exceptions.py`: الإعدادات والأمان والاستثناءات المشتركة.
- `backend/app/schemas/user.py`, `auth.py`, `session.py`: أشكال بيانات الطلبات والاستجابات.
- `backend/app/services/auth_service.py` و`session_service.py`: حالات الاستخدام ومنطق الأعمال.
- `backend/tests/test_auth.py`, `test_sessions.py`, `test_users.py`: اختبارات Backend.
- `backend/requirements.txt`: اعتماديات Python الموجودة للمشروع.
- لا يُنشأ ملف إعدادات مكرر: `.gitignore` موجود في جذر المشروع؛ أما ملفات الإعداد الإضافية فتُضاف فقط إذا ثبتت الحاجة إليها في مرحلة Backend.

تستدعي خدمات الأعمال واجهات Data Access Layer بدلاً من تنفيذ تفاصيل SQLite داخل نقاط النهاية أو خدمات المصادقة.

### Data Access Layer

تقع داخل نطاق Backend في `backend/database/` و`backend/models/` و`backend/repositories/`. يقتصر الهيكل على الكيانات الموجودة في تصميم قاعدة البيانات:

- `backend/database/connection.py` و`base.py`: إعداد الاتصال بقاعدة SQLite والأساس المشترك للتعامل معها.
- `backend/models/user.py` و`session.py`: تمثيل جدولي المستخدمين والجلسات.
- `backend/repositories/user_repository.py` و`session_repository.py`: عمليات حفظ البيانات واسترجاعها وتحديثها.
- `backend/backend-overview.md`: مدخل موجز لهيكل Backend وروابط مراجع الطبقات.

وفق ERD وقاموس البيانات، الصلاحية الإدارية ممثلة بالحقل `Users.is_admin` وليست كياناً أو جدولاً مستقلاً؛ لذلك لا تُنشأ ملفات `admin.py` أو `admin_repository.py` كي لا توحي بكيان غير موجود في تصميم البيانات.

تتعامل طبقة الأعمال مع واجهات المستودعات، بينما تتولى المستودعات تفاصيل الاستعلامات والتخزين. تظل SQLite مخزن البيانات لهذه الطبقة.

## اتجاه الطلبات والبيانات

اتجاه الطلب في العملية المعتادة هو:

`Flutter screen/widget → demo auth service → Authentication SDK service → SDK API client → Backend REST endpoint → Business service → Repository → SQLite`

تعود النتيجة في الاتجاه المعاكس: يقرأ المستودع البيانات أو يحفظها، ثم تنتقل نتيجة طبقة الأعمال إلى REST API، ويحوّلها SDK إلى نتيجة مفهومة للتطبيق، ثم تعرضها الواجهة للمستخدم. لا ينبغي أن تتجاوز الواجهة SDK للتواصل المباشر مع Backend، ولا ينبغي أن تتجاوز طبقة الأعمال المستودعات للتعامل المباشر مع SQLite.

## تفاعل المكونات

1. يستدعي تطبيق Flutter خدمة التطبيق عند تنفيذ المستخدم إجراءً مثل تسجيل الدخول.
2. تستدعي خدمة التطبيق واجهة Authentication SDK بدلاً من تكرار تفاصيل الشبكة.
3. تنسق خدمة SDK الطلب، ويستخدم API client اتصال HTTP لإرساله إلى Backend API، ثم تعالج الاستجابة وتخزين الرمز عبر وحدة التخزين عند الحاجة.
4. يستقبل Backend الطلب عبر نقطة REST API، ويتحقق من البيانات ويحوّلها إلى خدمة الأعمال المناسبة.
5. تنفذ خدمة الأعمال قواعد المصادقة وإدارة الجلسات، وتطلب من المستودعات قراءة البيانات أو تحديثها.
6. تتعامل المستودعات مع النماذج وقاعدة SQLite، ثم تعيد النتيجة صعوداً حتى تصل إلى Flutter.

## تطبيق مبادئ SOLID مستقبلاً

- **Single Responsibility Principle:** إبقاء العرض، واتصال HTTP، ومنطق المصادقة، والتخزين مسؤوليات منفصلة.
- **Open/Closed Principle:** توسيع طرق التخزين أو النقل عبر واجهات واضحة بدلاً من تعديل منطق الأعمال القائم.
- **Liskov Substitution Principle:** ضمان إمكانية استبدال تطبيقات الواجهات (مثل مستودع أو مخزن رموز بديل) دون تغيير السلوك المتوقع.
- **Interface Segregation Principle:** تعريف واجهات صغيرة حسب حاجة كل مكوّن بدلاً من واجهة عامة ضخمة.
- **Dependency Inversion Principle:** اعتماد منطق الأعمال على تجريدات الوصول إلى البيانات، لا على تفاصيل SQLite أو مكتباتها مباشرة.

تُطبق هذه المبادئ أثناء التنفيذ والاختبار، ولا يتضمن هذا الهيكل بحد ذاته تطبيقاً برمجياً لها.

</div>
