#ifndef CONFIG_H
#define CONFIG_H

#include <EEPROM.h>

class Config{
    private:
        void find();
        void write(char chars[7]);
        void get_inputs();
        void create_window();
        char config_inputs[7];
    public:
        char defaultConfig[7] = 'cwsadr';
        void init();
        char left;
        char right;
        char up;
        char down;
        char click;
};

#endif