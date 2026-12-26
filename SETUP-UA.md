# Автоматичне збереження відгуків (Cloudflare Worker + D1)
Сайт статичний, тому база розгортається окремо. Поки API не підключено, сайт чесно повідомляє, що онлайн-відгуки недоступні. Жодних фальшивих відгуків або зберігання лише в браузері.
1. У власному Cloudflare акаунті створити D1 database "mm-studio-reviews" і Worker. Установити Wrangler (npm install -D wrangler), виконати npx wrangler login.
2. Скопіювати wrangler.toml.example у wrangler.toml, указати справжній database_id та дозволені origins (без кінцевого /). Для Live Server додати фактичну адресу, наприклад http://127.0.0.1:5500.
3. Виконати npx wrangler d1 execute mm-studio-reviews --remote --file=schema.sql.
4. Виконати npx wrangler secret put RATE_SALT, використати довге випадкове значення, потім npx wrangler deploy.
5. У website/assets/config.js вказати reviewApi: "https://ВАШ-WORKER.workers.dev" (без кінцевого /). Оприлюднити website на своєму хостингу, протестувати заявку та збереження.
6. Відгуки автоматично потрапляють у D1 з approved=0. В Cloudflare D1 Console:
   SELECT id,name,service,rating,review,created_at FROM reviews WHERE approved=0 ORDER BY created_at DESC;
   UPDATE reviews SET approved=1 WHERE id='ID_ПЕРЕВІРЕНОГО_ВІДГУКУ';
   DELETE FROM reviews WHERE id='ID_ВІДГУКУ';
   Після схвалення відгук автоматично з'являється в обох мовних версіях. Публікація справжніх відгуків після модерації.
7. Уточніть політику конфіденційності з урахуванням реального хосту, процесорів та строків зберігання. Не публікуйте database ID як секрет авторизації; RATE_SALT ніколи не додавайте у website.
