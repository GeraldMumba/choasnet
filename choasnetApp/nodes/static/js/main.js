console.log('Chaosnet client loaded');
// small flair: occasionally show an alert about collapsing network
setTimeout(()=>{
    if (Math.random() < 0.12) {
        console.warn('Warning: network fragments detected.');
    }
}, 1500);
