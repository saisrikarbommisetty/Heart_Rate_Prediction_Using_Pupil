const signalCtx =
document.getElementById(
"signalChart"
);

const fftCtx =
document.getElementById(
"fftChart"
);

const signalChart =
new Chart(
signalCtx,
{
type:"line",
data:{
labels:[],
datasets:[{
label:"Signal",
data:[],
borderWidth:2,
tension:0.4
}]
},
options:{
responsive:true,
maintainAspectRatio:false
}
}
);

const fftChart =
new Chart(
fftCtx,
{
type:"line",
data:{
labels:[],
datasets:[{
label:"FFT",
data:[],
borderWidth:2,
tension:0.4
}]
},
options:{
responsive:true,
maintainAspectRatio:false
}
}
);

async function updateData(){

const response =
await fetch("/live_data");

const data =
await response.json();

document.getElementById(
"hr"
).innerHTML =
data.heart_rate;

document.getElementById(
"freq"
).innerHTML =
data.frequency;

document.getElementById(
"quality"
).innerHTML =
data.quality + "%";

document.getElementById(
"frames"
).innerHTML =
data.frames;

signalChart.data.labels =
data.signal.map(
(_,i)=>i
);

signalChart.data.datasets[0].data =
data.signal;

signalChart.update();

fftChart.data.labels =
data.fft.map(
(_,i)=>i
);

fftChart.data.datasets[0].data =
data.fft;

fftChart.update();

}

setInterval(
updateData,
1000
);