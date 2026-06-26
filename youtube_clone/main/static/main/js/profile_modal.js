const profileBtn = document.getElementById("profile-btn");
const profileModal = document.getElementById("profile-modal");

profileBtn.addEventListener("click", function (e) {

    e.stopPropagation();

    profileModal.classList.toggle("active");
});

document.addEventListener("click", function () {

    profileModal.classList.remove("active");
});