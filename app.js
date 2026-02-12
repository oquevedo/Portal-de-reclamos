const demoUser = {
  username: "admin",
  password: "1234",
};

const puzzle = [
  [1, 0, 0, 4],
  [0, 4, 1, 0],
  [2, 0, 4, 0],
  [0, 3, 0, 1],
];

const solution = [
  [1, 2, 3, 4],
  [3, 4, 1, 2],
  [2, 1, 4, 3],
  [4, 3, 2, 1],
];

const loginSection = document.getElementById("login-section");
const gameSection = document.getElementById("game-section");
const loginForm = document.getElementById("login-form");
const loginMessage = document.getElementById("login-message");
const gameMessage = document.getElementById("game-message");
const sudokuGrid = document.getElementById("sudoku-grid");
const checkBtn = document.getElementById("check-btn");
const resetBtn = document.getElementById("reset-btn");
const logoutBtn = document.getElementById("logout-btn");
const confettiCanvas = document.getElementById("confetti-canvas");
const confettiCtx = confettiCanvas.getContext("2d");

let confettiParticles = [];
let confettiAnimationId;

function setMessage(target, text, type = "") {
  target.textContent = text;
  target.className = `message ${type}`.trim();
}

function resizeCanvas() {
  confettiCanvas.width = window.innerWidth;
  confettiCanvas.height = window.innerHeight;
}

function createConfettiBurst() {
  const colors = ["#ff6b6b", "#ffd93d", "#6bffb0", "#6bc5ff", "#c98bff"];
  confettiParticles = Array.from({ length: 180 }, () => ({
    x: Math.random() * confettiCanvas.width,
    y: -20 - Math.random() * confettiCanvas.height * 0.35,
    size: 4 + Math.random() * 8,
    speedY: 2 + Math.random() * 4,
    speedX: -2 + Math.random() * 4,
    rotation: Math.random() * Math.PI * 2,
    spin: -0.16 + Math.random() * 0.32,
    color: colors[Math.floor(Math.random() * colors.length)],
    life: 60 + Math.random() * 80,
  }));
}

function drawConfetti() {
  confettiCtx.clearRect(0, 0, confettiCanvas.width, confettiCanvas.height);

  confettiParticles.forEach((particle) => {
    confettiCtx.save();
    confettiCtx.translate(particle.x, particle.y);
    confettiCtx.rotate(particle.rotation);
    confettiCtx.fillStyle = particle.color;
    confettiCtx.fillRect(-particle.size / 2, -particle.size / 2, particle.size, particle.size * 0.6);
    confettiCtx.restore();

    particle.y += particle.speedY;
    particle.x += particle.speedX;
    particle.rotation += particle.spin;
    particle.life -= 1;
  });

  confettiParticles = confettiParticles.filter(
    (particle) => particle.life > 0 && particle.y < confettiCanvas.height + 20,
  );

  if (confettiParticles.length > 0) {
    confettiAnimationId = requestAnimationFrame(drawConfetti);
  } else {
    confettiCtx.clearRect(0, 0, confettiCanvas.width, confettiCanvas.height);
    cancelAnimationFrame(confettiAnimationId);
  }
}

function launchConfetti() {
  cancelAnimationFrame(confettiAnimationId);
  createConfettiBurst();
  drawConfetti();
}

function showGame() {
  loginSection.classList.add("hidden");
  gameSection.classList.remove("hidden");
  renderGrid();
}

function showLogin() {
  gameSection.classList.add("hidden");
  loginSection.classList.remove("hidden");
  setMessage(gameMessage, "");
  setMessage(loginMessage, "");
  loginForm.reset();
}

function renderGrid() {
  sudokuGrid.innerHTML = "";
  puzzle.forEach((row, rowIndex) => {
    row.forEach((value, colIndex) => {
      const input = document.createElement("input");
      input.classList.add("cell");
      input.maxLength = 1;
      input.inputMode = "numeric";
      input.dataset.row = String(rowIndex);
      input.dataset.col = String(colIndex);

      if (value !== 0) {
        input.value = String(value);
        input.readOnly = true;
        input.classList.add("prefilled");
      }

      input.addEventListener("input", () => {
        input.value = input.value.replace(/[^1-4]/g, "");
        input.classList.remove("invalid");
        setMessage(gameMessage, "");
      });

      sudokuGrid.appendChild(input);
    });
  });
}

function collectBoard() {
  const board = Array.from({ length: 4 }, () => Array(4).fill(0));
  const cells = sudokuGrid.querySelectorAll(".cell");

  cells.forEach((cell) => {
    const row = Number(cell.dataset.row);
    const col = Number(cell.dataset.col);
    board[row][col] = Number(cell.value || 0);
  });

  return board;
}

function validateBoard() {
  const board = collectBoard();
  const cells = sudokuGrid.querySelectorAll(".cell");
  let hasEmpty = false;
  let hasError = false;

  cells.forEach((cell) => {
    const row = Number(cell.dataset.row);
    const col = Number(cell.dataset.col);

    if (!cell.value) {
      hasEmpty = true;
      return;
    }

    if (board[row][col] !== solution[row][col]) {
      hasError = true;
      cell.classList.add("invalid");
    }
  });

  if (hasEmpty) {
    setMessage(gameMessage, "Faltan casillas por completar.", "error");
    return;
  }

  if (hasError) {
    setMessage(gameMessage, "Hay números incorrectos. Inténtalo otra vez.", "error");
    return;
  }

  setMessage(gameMessage, "¡Perfecto! Resolviste el Sudoku 🎉", "ok");
  launchConfetti();
}

loginForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const username = document.getElementById("username").value.trim();
  const password = document.getElementById("password").value.trim();

  if (username === demoUser.username && password === demoUser.password) {
    setMessage(loginMessage, "Acceso correcto.", "ok");
    showGame();
    return;
  }

  setMessage(loginMessage, "Credenciales inválidas. Usa admin / 1234.", "error");
});

checkBtn.addEventListener("click", validateBoard);
resetBtn.addEventListener("click", renderGrid);
logoutBtn.addEventListener("click", showLogin);
window.addEventListener("resize", resizeCanvas);

resizeCanvas();
showLogin();
