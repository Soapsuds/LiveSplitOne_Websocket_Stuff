var Inotify = require('inotify-remastered-plus').Inotify;
var inotify = new Inotify(); //persistent by default, new Inotify(false) //no persistent
var WebSocketServer = require('ws').WebSocketServer;
const wss = new WebSocketServer({ port: 5678 });

var socket

wss.on("connection", function connection(ws) {
    console.log("connected");
    socket = ws
});

var callback = function(event) {
    console.log(event)
    socket.send('{"command": "splitOrStart"}');
}

var home_dir = {
    // Change this for a valid directory in your machine.
    path:      '/home/kristian/Games/sm64coopdx/log.txt',
    watch_for: Inotify.IN_MODIFY,
    callback:  callback
};

var home_watch_descriptor = inotify.addWatch(home_dir);