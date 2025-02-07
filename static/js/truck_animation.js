// Create a function that handles the `animation_end` event
const animationEnd = () => {
    let truck = document.getElementById('truck');
    let truckClass = truck.getAttribute('class');

    // Add the animation end class appended to the previous class
    truck.setAttribute('class', truckClass + ' animationEnd');
};

let animationEndEvent = new Event('animation_end');

// Cross browser implementation of adding the event listener
if (document.addEventListener) {
    document.addEventListener('animation_end', animationEnd, false);
} else {
    document.attachEvent('animation_end', animationEnd);
}

setTimeout(() => {
    lettersAppear();
}, 4000);

// Set the timeout with the same duration as the animation.
setTimeout(() => {

        document.dispatchEvent(animationEndEvent);
}, 8000);

const lettersAppear = () => {
    const sentence = 'CONNECTING THE REGION TO THE WORLD'
    const headerContainer = document.getElementById('headerContainer');
    let count = 0;
    const generateSentence = setInterval(function () {
        if(count===sentence.length-1) {
            clearInterval(generateSentence);
        }
        const sentenceElement = document.createElement('span');
        sentenceElement.appendChild(document.createTextNode(sentence[count]));
        headerContainer.appendChild(sentenceElement);
        count++;
    }, 50)
}

