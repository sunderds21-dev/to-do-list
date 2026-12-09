
function addTask() {
    let input = document.getElementById("taskInput");
    let task = input.value.trim();

    if (task === "") {
        alert("Please enter a task!");
        return;
    }
    let li = document.createElement("li");
    let span = document.createElement("span");
    span.textContent = task;

    let actions = document.createElement("div");
    actions.className = "actions";

    let completeBtn = document.createElement("button");
    completeBtn.textContent = "Done";
    completeBtn.className = "complete";

    completeBtn.onclick = function() {
        li.classList.toggle("completed");
    };

    let deleteBtn = document.createElement("button");
    deleteBtn.textContent = "Delete";
    deleteBtn.className = "delete";

    deleteBtn.onclick = function() {
        li.remove();
    };

    actions.append(completeBtn, deleteBtn);
    li.append(span, actions);

    document.getElementById("taskList").appendChild(li);

    input.value = "";
}
