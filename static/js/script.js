/* =====================================
   STOCKCONTROL ERP - SCRIPT.JS
===================================== */

document.addEventListener("DOMContentLoaded", () => {

    /* =========================
       MODO ESCURO
    ========================= */

    const darkModeBtn = document.getElementById("darkMode");
    const body = document.body;

    // Aplica o tema salvo ao carregar a página
    if (localStorage.getItem("tema") === "dark") {
        body.classList.add("dark");
    }

    darkModeBtn.addEventListener("click", () => {
        body.classList.toggle("dark");

        localStorage.setItem(
            "tema",
            body.classList.contains("dark") ? "dark" : "light"
        );
    });


    /* =========================
       PESQUISA AUTOMÁTICA NA TABELA
    ========================= */

    const inputPesquisa = document.getElementById("pesquisa");
    const linhas = document.querySelectorAll(".tabela tbody tr");

    inputPesquisa.addEventListener("input", () => {

        const termo = inputPesquisa.value.toLowerCase().trim();

        linhas.forEach((linha) => {
            const texto = linha.textContent.toLowerCase();
            linha.style.display = texto.includes(termo) ? "" : "none";
        });

    });


    /* =========================
       ANIMAÇÃO ESCALONADA DOS CARDS
    ========================= */

    document.querySelectorAll(".card").forEach((card, index) => {
        card.style.animationDelay = `${index * 0.1}s`;
    });


    /* =========================
       ANIMAÇÃO NAS LINHAS DA TABELA
    ========================= */

    document.querySelectorAll(".tabela tbody tr").forEach((linha, index) => {
        linha.style.opacity = "0";
        linha.style.animation = `aparecer .4s ease forwards`;
        linha.style.animationDelay = `${index * 0.05}s`;
    });

});
