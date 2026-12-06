
let current_num = "";
let prev_num = "";
let operator = "";
let display = "0";

const answer = document.querySelector(".Answer");

const buttons = document.querySelectorAll("[data-btn]");

buttons.forEach(button => {

    button.addEventListener("click", async () => {

        const btn = button.dataset.btn;

        try {

            const response = await fetch("/calculate", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    btn: btn,
                    current_num: current_num,
                    prev_num: prev_num,
                    operator: operator,
                    display: display
                })

            });

            if (!response.ok) {
                throw new Error("Server error");
            }

            const data = await response.json();

            current_num = data.current_num;
            prev_num = data.prev_num;
            operator = data.operator;
            display = data.display;

            answer.value = display;

        } catch (error) {

            console.error(error);
            answer.value = "Error";

        }

    });

});
