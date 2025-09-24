const API_ENDPOINT = 'https://functions.yandexcloud.net/d4etk0b4v1rdoegf23a8';

export async function callApi(path, method = 'GET', payload = {}) {
  const res = await fetch(API_ENDPOINT + path, {
    method: method,
    body: JSON.stringify(payload),
  });
  return res.json();
}
