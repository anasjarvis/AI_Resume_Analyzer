
const resumeInput =
    document.getElementById("resumeInput");

const dropZone =
    document.getElementById("dropZone");

const selectedFile =
    document.getElementById("selectedFile");

const analyzeButton =
    document.getElementById("analyzeButton");

const loadingCard =
    document.getElementById("loadingCard");

const resultSection =
    document.getElementById("resultSection");


let selectedResume = null;


/* ==========================================
   FILE SELECT
========================================== */

resumeInput.addEventListener(
    "change",
    function () {

        if (this.files.length > 0) {

            handleFile(this.files[0]);

        }

    }
);


/* ==========================================
   DRAG OVER
========================================== */

dropZone.addEventListener(
    "dragover",
    function (event) {

        event.preventDefault();

        dropZone.classList.add("dragover");

    }
);


/* ==========================================
   DRAG LEAVE
========================================== */

dropZone.addEventListener(
    "dragleave",
    function () {

        dropZone.classList.remove("dragover");

    }
);


/* ==========================================
   DROP
========================================== */

dropZone.addEventListener(
    "drop",
    function (event) {

        event.preventDefault();

        dropZone.classList.remove("dragover");


        if (
            event.dataTransfer.files.length > 0
        ) {

            handleFile(
                event.dataTransfer.files[0]
            );

        }

    }
);


/* ==========================================
   HANDLE FILE
========================================== */

function handleFile(file) {

    const isPDF =
        file.type === "application/pdf" ||
        file.name.toLowerCase().endsWith(".pdf");


    if (!isPDF) {

        selectedFile.textContent =
            "⚠ Please select a PDF file.";

        selectedFile.style.color =
            "#d94a4a";

        analyzeButton.disabled = true;

        selectedResume = null;

        return;
    }


    selectedResume = file;


    selectedFile.textContent =
        "✓ " + file.name;


    selectedFile.style.color =
        "#198754";


    analyzeButton.disabled = false;

}


/* ==========================================
   ANALYZE BUTTON
========================================== */

analyzeButton.addEventListener(
    "click",
    analyzeResume
);


/* ==========================================
   ANALYZE RESUME
========================================== */

async function analyzeResume() {

    if (!selectedResume) {

        return;

    }


    analyzeButton.disabled = true;

    loadingCard.style.display = "flex";

    resultSection.style.display = "none";


    const formData =
        new FormData();


    formData.append(
        "resume",
        selectedResume
    );


    try {

        const response =
            await fetch(
                "/analyze",
                {
                    method: "POST",
                    body: formData
                }
            );


        const data =
            await response.json();


        if (!data.success) {

            alert(
                data.error ||
                "Unable to analyze resume."
            );

            return;

        }


        displayResults(data);


    }

    catch (error) {

        console.error(
            "Analysis error:",
            error
        );


        alert(
            "Unable to connect to the server."
        );

    }

    finally {

        loadingCard.style.display =
            "none";

        analyzeButton.disabled =
            false;

    }

}


/* ==========================================
   DISPLAY RESULTS
========================================== */

function displayResults(data) {

    document.getElementById(
        "fileName"
    ).textContent =
        data.filename;


    document.getElementById(
        "score"
    ).textContent =
        data.score;


    displaySkills(
        data.skills
    );


    displayList(
        "experience",
        data.experience
    );


    displayList(
        "education",
        data.education
    );


    displayList(
        "projects",
        data.projects
    );


    displayList(
        "strengths",
        data.strengths
    );


    displayList(
        "weaknesses",
        data.weaknesses
    );


    displayList(
        "recommendations",
        data.recommendations
    );


    resultSection.style.display =
        "block";


    setTimeout(() => {

        resultSection.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

    }, 100);

}


/* ==========================================
   DISPLAY SKILLS
========================================== */

function displaySkills(skills) {

    const container =
        document.getElementById("skills");


    container.innerHTML = "";


    if (
        !skills ||
        skills.length === 0
    ) {

        container.innerHTML =
            `<span class="empty-text">
                No skills detected
             </span>`;

        return;

    }


    skills.forEach(
        function (skill) {

            const tag =
                document.createElement(
                    "span"
                );


            tag.className =
                "skill-tag";


            tag.textContent =
                skill;


            container.appendChild(
                tag
            );

        }
    );

}


/* ==========================================
   DISPLAY LIST
========================================== */

function displayList(
    elementId,
    items
) {

    const element =
        document.getElementById(
            elementId
        );


    element.innerHTML = "";


    if (
        !items ||
        items.length === 0
    ) {

        const li =
            document.createElement(
                "li"
            );


        li.textContent =
            "No information detected.";


        element.appendChild(li);


        return;

    }


    items.forEach(
        function (item) {

            const li =
                document.createElement(
                    "li"
                );


            li.textContent =
                item;


            element.appendChild(
                li
            );

        }
    );

}


/* ==========================================
   NAVIGATION BUTTONS
========================================== */

const navItems =
    document.querySelectorAll(
        ".nav-item"
    );


navItems.forEach(
    function (item) {

        item.addEventListener(
            "click",
            function () {

                navItems.forEach(
                    function (nav) {

                        nav.classList.remove(
                            "active"
                        );

                    }
                );


                this.classList.add(
                    "active"
                );

            }
        );

    }
);