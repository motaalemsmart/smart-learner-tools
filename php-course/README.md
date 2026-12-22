# PHP Interactive Lab — المتعلم الذكي

مسودة مختبر PHP تفاعلي موازٍ للدورة النظرية المنشورة على WordPress، ويضم 19 درسًا من الأساسيات حتى مشروع سجل الملاحظات.

## المسار
- GitHub Pages path: `/php-course/`
- Planned URL: https://motaalemsmart.github.io/smart-learner-tools/php-course/
- WordPress theory course: https://motaalemsmart.wordpress.com/courses/php-web-development-from-zero/

## Runtime
Uses the official WordPress PHP WebAssembly packages through esm.sh:
- `@php-wasm/universal`
- `@php-wasm/web`
- PHP runtime 8.5

PHP runs in the learner's browser through WebAssembly. It does not execute on the WordPress site or a remote PHP server. Database/network-dependent lessons are conceptual demonstrations; PDO/MySQL and persistent server-side storage must be completed in a local or hosted PHP environment.

## Status
Draft branch only: `feature/php-interactive-lab`.
Do not link from the public WordPress academy page until runtime, mobile layout, all lessons, and the exercise examples are tested in a real browser.
