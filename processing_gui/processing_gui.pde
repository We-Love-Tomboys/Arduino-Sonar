import processing.serial.*;

Serial myPort;          // Serial port for Arduino
int angle = 0;
int distance = 0;
float maxDistance = 200; // Maximum distance of sensor (cm)

ArrayList<PVector> points = new ArrayList<PVector>();

void setup() {
  size(600, 600);
  background(0);
  smooth();
  myPort = new Serial(this, "COM4", 9600); // Change to your Arduino port
}

void draw() {
  // Fade background for trailing effect
  fill(0, 30);
  noStroke();
  rect(0, 0, width, height);

  translate(width/2, height/2); // Radar center

  // Draw radar circles
  stroke(0, 100, 0);
  noFill();
  for(int r=50; r<=250; r+=50){
    ellipse(0, 0, r*2, r*2);
  }

  // Draw cross lines
  line(-width/2, 0, width/2, 0);
  line(0, -height/2, 0, height/2);

  // Read serial data from Arduino
  while(myPort.available() > 0){
    String inData = myPort.readStringUntil('.');
    if(inData != null){
      inData = trim(inData);
      String[] parts = split(inData, ',');
      if(parts.length == 2){
        try{
          angle = int(parts[0]);
          distance = int(parts[1]);
          if(distance > 0){ // ignore -1
            float r = map(distance, 0, maxDistance, 0, 250);
            float a = radians(angle - 90);
            float x = r * cos(a);
            float y = r * sin(a);
            points.add(new PVector(x, y));
          }
        } catch(Exception e){
          // ignore bad data
        }
      }
    }
  }

  // Draw sweep line
  if(points.size() > 0){
    PVector last = points.get(points.size()-1);
    stroke(0, 255, 0);
    line(0, 0, last.x, last.y);
  }

  // Draw all points with fading effect
  for(int i = 0; i < points.size(); i++){
    PVector p = points.get(i);
    float alpha = map(i, 0, points.size(), 0, 255);
    noStroke();
    fill(0, 255, 0, alpha);
    ellipse(p.x, p.y, 8, 8);
  }

  // Limit number of points for trail
  if(points.size() > 50){
    points.remove(0);
  }
}
