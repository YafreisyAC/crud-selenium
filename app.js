if (localStorage.getItem("auth") !== "true") {
  window.location.href = "login.html";
}

let tasks = JSON.parse(localStorage.getItem("tasks")) || [];

function saveTasks() {
  localStorage.setItem("tasks", JSON.stringify(tasks));
}

function showMessage(text, type = "success") {
  const message = document.getElementById("message");
  message.textContent = text;

  if (type === "error") {
    message.className = "message error-text";
  } else {
    message.className = "message success-text";
  }

  setTimeout(() => {
    message.textContent = "";
    message.className = "message";
  }, 2500);
}

function isValidTaskText(text) {
  const cleanText = text.trim();

  if (cleanText === "") return false;
  if (/^["']+$/.test(cleanText)) return false;

  return true;
}

function addTask() {
  const input = document.getElementById("taskInput");
  const taskText = input.value.trim();

  if (!isValidTaskText(taskText)) {
    showMessage("Ingresa una tarea válida", "error");
    return;
  }

  if (taskText.length < 3) {
    showMessage("La tarea debe tener al menos 3 caracteres", "error");
    return;
  }

  const task = {
    id: Date.now(),
    text: taskText
  };

  tasks.push(task);
  saveTasks();
  renderTasks();

  input.value = "";
  showMessage("Tarea agregada correctamente", "success");
}

function renderTasks() {
  const tableBody = document.getElementById("taskTableBody");
  tableBody.innerHTML = "";

  if (tasks.length === 0) {
    tableBody.innerHTML = `
      <tr>
        <td colspan="3" class="empty-state">No hay tareas registradas</td>
      </tr>
    `;
    return;
  }

  tasks.forEach((task, index) => {
    const row = document.createElement("tr");

    row.innerHTML = `
      <td>${index + 1}</td>
      <td class="task-text">${task.text}</td>
      <td class="actions">
        <button class="btn btn-edit" onclick="editTask(${task.id})">Editar</button>
        <button class="btn btn-delete" onclick="deleteTask(${task.id})">Eliminar</button>
      </td>
    `;

    tableBody.appendChild(row);
  });
}

function editTask(id) {
  const task = tasks.find(t => t.id === id);

  if (!task) return;

  const newText = prompt("Editar tarea:", task.text);

  if (newText === null) {
    return;
  }

  const cleanText = newText.trim();

  if (!isValidTaskText(cleanText)) {
    showMessage("La tarea editada no es válida", "error");
    return;
  }

  if (cleanText.length < 3) {
    showMessage("La tarea editada debe tener al menos 3 caracteres", "error");
    return;
  }

  task.text = cleanText;
  saveTasks();
  renderTasks();
  showMessage("Tarea editada correctamente", "success");
}

function deleteTask(id) {
  const confirmDelete = confirm("¿Seguro que deseas eliminar esta tarea?");

  if (!confirmDelete) {
    return;
  }

  tasks = tasks.filter(task => task.id !== id);
  saveTasks();
  renderTasks();
  showMessage("Tarea eliminada correctamente", "success");
}

function logout() {
  localStorage.removeItem("auth");
  window.location.href = "login.html";
}

renderTasks();