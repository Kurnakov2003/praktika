"use strict";

let value = 0;
const result = document.getElementById("result");
const plus = document.getElementById("plus");
const minus = document.getElementById("minus");
const message = document.getElementById("message");

function update() {
  result.textContent = String(value);
  result.style.backgroundColor = value > 0 ? "yellow" : value < 0 ? "green" : "red";
  plus.disabled = value === 10;
  minus.disabled = value === -10;
  message.textContent = Math.abs(value) === 10
    ? "вы достигли экстремального значения" : "";
}

plus.addEventListener("click", () => {
  if (value < 10) value += 1;
  update();
});

minus.addEventListener("click", () => {
  if (value > -10) value -= 1;
  update();
});

update();
