const maygt = document.querySelector("#maygt");
const email = document.querySelector("#email");
const nuuts = document.querySelector("#nuuts");
const davtakh = document.querySelector("#davtakh");
const emailAldaa = document.querySelector("#email_aldaa");
const nuutsAldaa = document.querySelector("#nuuts_aldaa");
const davtakhAldaa = document.querySelector("#davtakh_aldaa");
const amjilt = document.querySelector("#amjilt");

maygt.addEventListener("submit", function (e) {
  e.preventDefault();

  let zov = true;
  emailAldaa.textContent = "";
  nuutsAldaa.textContent = "";
  davtakhAldaa.textContent = "";
  amjilt.textContent = "";

  // 1. Имэйл шалгах
  if (email.value.trim() === "") {
    emailAldaa.textContent = "Имэйлээ бичнэ үү";
    zov = false;
  } else if (!email.value.includes("@")) {
    emailAldaa.textContent = "Имэйл @ тэмдэгт агуулсан байх ёстой";
    zov = false;
  }

  // 2. Нууц үг шалгах
  if (nuuts.value.length < 6) {
    nuutsAldaa.textContent = "Нууц үг 6-аас доошгүй тэмдэгттэй байх ёстой";
    zov = false;
  }

  // 3. Нууц үг давхцаж байгаа эсэх
  if (davtakh.value !== nuuts.value) {
    davtakhAldaa.textContent = "Нууц үг таарахгүй байна";
    zov = false;
  }

  console.log("Маягт зөв эсэх:", zov);

  if (zov) {
    amjilt.textContent = "Амжилттай бүртгүүллээ!";
    maygt.reset();
  }
});
