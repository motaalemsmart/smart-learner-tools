# مختبر قواعد البيانات وSQL — المتعلم الذكي

مسودة مختبر تفاعلي موازٍ للدورة النظرية المنشورة على WordPress.

## المسارات
- GitHub Pages path: `/sql-course/`
- Planned URL: https://motaalemsmart.github.io/smart-learner-tools/sql-course/
- WordPress theory course: https://motaalemsmart.wordpress.com/courses/databases-sql-from-zero/
- Academy page: https://motaalemsmart.wordpress.com/learn-programming/

## Runtime
Uses the official sql.js browser build from `https://sql.js.org/dist/sql-wasm.js`.
The SQL engine is SQLite compiled to WebAssembly and runs in the learner's browser.

## Scope and limitations
- The lab includes 18 course topics plus a final project activity (19 learning steps).
- The sample database is created in memory when the page loads.
- Progress is stored locally in the browser; database changes are not persistent.
- This is an SQLite learning environment, not a live MySQL/PostgreSQL server and not connected to the WordPress database.
- SQL syntax and behavior can differ between SQLite, MySQL, and PostgreSQL.

## Validation
The 19 lesson query examples were executed locally against SQLite during initial authoring and passed. Browser runtime loading, visual/mobile review, and Pages deployment still require a real browser check.

## Status
Draft branch only: `feature/sql-interactive-lab`.
Do not link from the public WordPress academy page until browser runtime, all lesson flows, and mobile layout have been tested.
