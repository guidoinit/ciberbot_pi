// CIBERBOT PI - MODELLO PARAMETRICO SCOCCA 3D (OpenSCAD)
// Autore: Guido Agostini
// Licenza: CERN Open Hardware Licence v2 - Permissive (CERN-OHL-P v2)

$fn = 60;

module base_ciberbot() {
    difference() {
        // Corpo principale inclinato ergonomico
        hull() {
            cube([220, 180, 15]);
            translate([10, 40, 85]) cube([200, 130, 10]);
        }
        // Vano interno elettronica (Raspberry Pi 5 + Vivavoce USB)
        translate([12, 12, 4]) cube([196, 156, 75]);
        
        // Alloggiamento Display Touchscreen 7" frontale (165x100mm)
        translate([27.5, 8, 22]) rotate([65, 0, 0]) cube([165, 100, 15]);
        
        // Foro Sensore Temperatura IR MLX90614 (frontale alto)
        translate([110, 35, 85]) cylinder(h=20, d=14);
        
        // Nicchia laterale destra schermata per Pulsossimetro MAX30102
        translate([195, 70, 25]) cube([30, 35, 22]);
        
        // Foro passacavi collo Pan-Tilt
        translate([110, 110, 80]) cylinder(h=25, d=24);
        
        // Feritoie di aerazione posteriori
        for (x = [40 : 20 : 180]) {
            translate([x, 172, 20]) cube([8, 12, 40]);
        }
    }
}

module testa_camera() {
    difference() {
        // Guscio arrotondato testa robotica
        minkowski() {
            cube([80, 50, 50], center=true);
            sphere(r=8);
        }
        // Svuotamento interno
        cube([72, 44, 42], center=true);
        
        // Foro obiettivo Pi Camera Module 3
        translate([-15, -30, 0]) rotate([90, 0, 0]) cylinder(h=15, d=18);
        
        // Foro Anello LED ausiliario 5V
        translate([18, -30, 0]) rotate([90, 0, 0]) cylinder(h=15, d=24);
        
        // Foro inferiore fissaggio staffa Tilt
        translate([0, 0, -32]) cylinder(h=15, d=16);
    }
}

// Renderizza i due componenti affiancati sul piatto di stampa
base_ciberbot();
translate([110, 260, 33]) testa_camera();
