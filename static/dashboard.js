/* =========================================================
   Section Navigation
========================================================= */
const navItems = document.querySelectorAll(".nav-links li");
const sections = document.querySelectorAll(".section");

navItems.forEach(item => {
  item.addEventListener("click", () => {
    // deactivate all
    navItems.forEach(i => i.classList.remove("active"));
    sections.forEach(s => s.classList.remove("active"));

    // activate target
    const target = item.getAttribute("data-section");
    item.classList.add("active");
    document.getElementById(target).classList.add("active");
  });
});

/* =========================================================
   Course → View Students
========================================================= */
const viewButtons = document.querySelectorAll(".read-more");
const studentList = document.getElementById("studentList");
const studentNote = document.getElementById("student-note");

viewButtons.forEach(btn => {
  btn.addEventListener("click", () => {
    const courseId = btn.dataset.id;
    const courseCard = btn.closest(".course-card");
    const courseName = courseCard.querySelector("h4").textContent.trim();

    // switch view to Students section
    document.querySelector('[data-section="students"]').click();

    studentNote.textContent = `Students enrolled in ${courseName}:`;
    studentList.innerHTML = "<li>Loading...</li>";

    // fetch dynamic JSON from Flask
    fetch(`/course/${courseId}/students`)
      .then(res => res.json())
      .then(data => {
        if (!data.length) {
          studentList.innerHTML = "<li>No students found for this course.</li>";
        } else {
          studentList.innerHTML = data
            .map(s => `<li class="student-item" data-name="${s.student_name}">
                        ${s.student_name} ✅
                      </li>`)
            .join("");

          // attach click handlers for sidebar open
          attachSidebarHandlers();
        }
      })
      .catch(() => {
        studentList.innerHTML = "<li>Error loading students.</li>";
      });
  });
});

/* =========================================================
   Sidebar (students' details) 
========================================================= */
const sidebar = document.getElementById("sidebar");
const closeSidebar = document.getElementById("closeSidebar");
const studentNameEl = document.getElementById("studentName");
const percentEl = document.getElementById("attendancePercent");
const presentEl = document.getElementById("daysPresent");
const missedEl = document.getElementById("daysMissed");

function attachSidebarHandlers() {
  const studentItems = document.querySelectorAll(".student-item");
  studentItems.forEach(item => {
    item.addEventListener("click", () => {
      const name = item.dataset.name;
      studentNameEl.textContent = name;
      // placeholder random stats for now
      const percent = Math.floor(Math.random() * 21) + 80; // 80–100 %
      const missed = Math.floor((100 - percent) / 5);
      const present = 25 - missed;

      percentEl.textContent = `${percent}%`;
      presentEl.textContent = present;
      missedEl.textContent = missed;

      sidebar.classList.add("open");
    });
  });
}

// close sidebar
closeSidebar.addEventListener("click", () => {
  sidebar.classList.remove("open");
});