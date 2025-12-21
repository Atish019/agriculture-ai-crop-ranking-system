async function predict() {
  const data = {
    N: +N.value,
    P: +P.value,
    K: +K.value,
    temperature: +temperature.value,
    humidity: +humidity.value,
    ph: +ph.value,
    rainfall: +rainfall.value
  };

  const res = await fetch("/api/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });

  const result = await res.json();
  document.getElementById("output").textContent =
    JSON.stringify(result, null, 2);
}
