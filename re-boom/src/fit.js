// Where the word stands on the first screen of a tall window: between the heading and the button.
// t: tangent of half the vertical field of view, sh: how far the picture is moved down, part of the height.
// The page and the still picture that is shown while it loads use the same numbers.
export function heroFit(W,H,bar){
  var a=.1454,b=-.1875,y1=.124*H+2*Math.min(.136*W,.08*H)+Math.max(10,.014*H),y2=H-bar-.05*H-56-Math.max(10,.016*H);
  var t=Math.max(.156*H/W,H/2*(a-b)/(y2-y1));return{t:t,sh:((y1+y2)/2-H/2*(1-(a+b)/2/t))/H};
}
