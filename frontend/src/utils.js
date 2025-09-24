const API_ENDPOINT = 'https://d5deps532l4lufbcmnk4.4b4k4pg5.apigw.yandexcloud.net';

export async function callApi(path, method = 'GET', payload = null) {
  const res = await fetch(API_ENDPOINT + path, {
    method: method,
    body: payload ? JSON.stringify(payload) : null,
    headers: payload ? {
      'Content-Type': 'application/json',
    } : undefined,
  });
  return res.json();
}
