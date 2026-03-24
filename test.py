let tasks = [];

function addTask() {
  let input = document.getElementById("taskInput");
  let text = input.value;

  if (text === "") return;

  tasks.push(text);

  showTasks();
  input.value = "";
}

function showTasks() {
  let list = document.getElementById("taskList");
  list.innerHTML = "";

  tasks.forEach((task) => {
    let li = document.createElement("li");
    li.innerText = task;
    list.appendChild(li);
  });
}
print("hi")
