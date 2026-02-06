function predict() {

  const data = {
    age: document.getElementById("age").value,
    history: document.getElementById("history").value,
    patient: document.getElementById("patient").value,
    medication: document.getElementById("medication").value,
    severity: document.getElementById("severity").value,
    breath: document.getElementById("breath").value,
    vision: document.getElementById("vision").value,
    nose: document.getElementById("nose").value,
    diagnosed: document.getElementById("diagnosed").value,
    sys: document.getElementById("sys").value,
    dia: document.getElementById("dia").value,
    diet: document.getElementById("diet").value
  };

  const btn = document.querySelector(".analyze-btn");
  btn.innerText = "Analyzing...";
  btn.disabled = true;

  fetch("/predict", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(data)
  })
  .then(res => res.json())
  .then(res => {
    localStorage.setItem("stage", res.stage);
    localStorage.setItem("suggestion", res.suggestion);
    window.location.href = "/result";
  })
  .catch(() => {
    alert("Server not responding. Check Flask.");
    btn.innerText = "Analyze Health Risk";
    btn.disabled = false;
  });
}