const dropZone = document.getElementById("drop-zone");

const fileInput = document.getElementById("transcript_file");

const fileName = document.getElementById("file-name");

dropZone.addEventListener("click", () => {

    fileInput.click();

});

fileInput.addEventListener("change", () => {

    if(fileInput.files.length>0){

        fileName.textContent=fileInput.files[0].name;

    }

});

dropZone.addEventListener("dragover",(e)=>{

    e.preventDefault();

    dropZone.classList.add("dragover");

});

dropZone.addEventListener("dragleave",()=>{

    dropZone.classList.remove("dragover");

});

dropZone.addEventListener("drop",(e)=>{

    e.preventDefault();

    dropZone.classList.remove("dragover");

    fileInput.files=e.dataTransfer.files;

    fileName.textContent=fileInput.files[0].name;

});