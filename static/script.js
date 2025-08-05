document.addEventListener('DOMContentLoaded', () => {
  // 🔘 FILTER BUTTONS FUNCTIONALITY
  const allBtn = document.getElementById("alltask");
  const completeBtn = document.getElementById("showCompleted");
  const uncompleteBtn = document.getElementById("UnCompelte");

  allBtn.addEventListener("click", () => {
    document.querySelectorAll(".task").forEach(row => {
      row.style.display = "";
    });
  });

  completeBtn.addEventListener("click", () => {
    document.querySelectorAll(".task").forEach(row => {
      if (row.classList.contains("completed")) {
        row.style.display = "";
      } else {
        row.style.display = "none";
      }
    });
  });

  uncompleteBtn.addEventListener("click", () => {
    document.querySelectorAll(".task").forEach(row => {
      if (row.classList.contains("uncompleted")) {
        row.style.display = "";
      } else {
        row.style.display = "none";
      }
    });
  });

  // ✅ CHECKBOX CHANGE -> BACKEND UPDATE
  document.querySelectorAll(".task-checkbox").forEach(checkbox => {
    checkbox.addEventListener("change", () => {
      const sno = checkbox.dataset.sno;
      const completed = checkbox.checked;

      fetch(`/toggle/${sno}`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ completed: completed })
      })
      .then(res => res.json())
      .then(data => {
        console.log("Updated:", data);
        location.reload(); // Optional: remove this if you want DOM update without refresh
      });
    });
  });
});
