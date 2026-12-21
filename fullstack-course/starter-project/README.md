# منصة إدارة الدورات — Full Stack
مشروع بداية تعليمي يجمع React وExpress وMongoDB عبر Mongoose.

## المتطلبات
Node.js LTS حديث، npm، وقاعدة MongoDB محلية أو Atlas.

## تشغيل Backend
```bash
cd backend
npm install
cp .env.example .env
# عدّل MONGODB_URI داخل .env
npm run dev
```
API على http://localhost:5000 — فحص الصحة /api/health.

## تشغيل Frontend
في طرفية ثانية:
```bash
cd frontend
npm install
npm run dev
``
افتح عنوان Vite المحلي. يمكن تحديد VITE_API_URL في ملف frontend/.env.local إذا تغيّر عنوان API.

## مسارات API
GET /api/health, GET /api/courses, GET /api/courses/:id, POST /api/courses, PATCH /api/courses/:id, DELETE /api/courses/:id.

## أمان
هذا starter تعليمي وليس جاهزًا للإنتاج. أضف المصادقة والتفويض وrate limiting والاختبارات والنسخ الاحتياطية وHTTPS قبل النشر. لا ترفع .env أو أسرار الاتصال إلى GitHub.
