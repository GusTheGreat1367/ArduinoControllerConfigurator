#include "config.h"
/*
BASE config file:
cwsadr

the syntax is:
c for config found, if the address it should be at is not c, remake a config
controller up
controller down
controller left
controller right
controller click
*/
// todo:
// this code runs when the arduino is plugged in
// it scans the arduino for a "config" file, 
// either it finds one or creates a new defult one
// then activates the gui window with the config file inputs pre-setup
// if the config window gets "Save and Quit"s, it rewrites the config file by just getting the current input as a char 
// then just finds the line associated with each inputs and re-writes them for whatever was written in the box, so 
// technically a user could put more than just a character in each box,
// but make it so that you CAN ONLY WRITE 1 CHARACTER PER BOX
// use EEPROM.h for this writing/finding code

// see how to do the EEPROM.h setup in this file

// run init() in the setup() in the .ino file
// find() finds or writes a new config file to storage
// write() writes a new config file or the updated file
// get_inputs() gets the gui window inputs after the save and quit
// create_window() creates the config window

// the .ino file just needs to be the get controller input and then find the char 
// left, right, up, down, or click for the Keyboard.click() input
// these are in the public part of the class so they can be seen, but they cannot be changed

// this would be easier to do in the arduino IDE, but it is very important this creates the 

void Config::init(){
    find();
}

void Config::find(){ // can only run ONE time!
    Config c;
    int start = 0;
    char data[7];
    EEPROM.get(start, data);
    // check data, if not a valid config, write a new config 
    if(data[0] != 'c'){c.write(c.defaultConfig);} 
}
void Config::write(char data[7]){ // can only run ONE time!
    int start = 0;
    EEPROM.put(start, data);
}
void Config::get_inputs(){
    // get inputs from the python window
}
void Config::create_window(){
    // either make an individual window OR runs the python GUI window, gets the revised inputs somehow, and uses that to revise config
    // python gui.py will somehow have to be run because I am not writing the equivilent for FLTK in C++
}