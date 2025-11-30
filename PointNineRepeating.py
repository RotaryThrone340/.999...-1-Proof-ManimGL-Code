from manimlib import *

class TestScene(Scene):
    def construct(self):
        # Welcome
        text = Text("Hello!", font_size=64)
        text.shift([0, 0, 0])
        self.play(Write(text))
        
        self.wait(.5)

        self.play(Uncreate(text))
        
        # Continue with intro text
        txt2 = Text("In a recent community post on my Youtube Channel,").shift([0, .5, 0])
        txt3 = Text("I explained how I got into a debate with my math").shift([0, 0, 0])
        txt4 = Text("teacher about whether or not 0.999... equals 1.").shift([0, -.5, 0])
        self.play(Write(txt2))
        self.play(Write(txt3))
        self.play(Write(txt4))

        self.wait(3)

        self.play(
            txt2.animate.shift([0, 5, 0]),
            txt3.animate.shift([0, 5, 0]),
            txt4.animate.shift([0, 5, 0])
        )
        self.play(Uncreate(txt2), Uncreate(txt3), Uncreate(txt4), run_time=.01)
        
        # Note what she thought
        txt2 = Text("To my surprise, my math teacher insisted that").shift([0, .25, 0])
        txt3 = Text("0.999... is actually less than 1.").shift([0, -.25, 0])
        self.play(Write(txt2))
        self.play(Write(txt3))

        self.wait(2)

        self.play(txt2.animate.shift([0, 5, 0]), txt3.animate.shift([0, 5, 0]))
        self.play(Uncreate(txt2), Uncreate(txt3), run_time=.01)
        
        # Point towards post
        txt2 = Text("If you want to read the full story, it is in my").shift([0, .25, 0])
        txt3 = Text("community post tab. (And the description)").shift([0, -.25, 0])
        self.play(Write(txt2))
        self.play(Write(txt3))

        self.wait(1.5)

        self.play(txt2.animate.shift([0, 5, 0]), txt3.animate.shift([0, 5, 0]))
        self.play(Uncreate(txt2), Uncreate(txt3), run_time=.01)
        
        # Start with how I proved it to her
        txt2 = Text("To prove to her that 0.999... equals 1")
        txt3 = Text("I used the classic algebraic method.")
        self.play(Write(txt2))
        self.play(Write(txt3), txt2.animate.shift([0, .5, 0]))

        self.wait(2)

        self.play(txt2.animate.shift([-2, 3, 0]), txt3.animate.shift([-2, 3, 0]))
        

        # Show algebra proof
        proof1 = Text(r"x = 0.999...").shift([0, 1.25, 0])
        proof2 = Text(r"10x = 9.999...").shift([0, .75, 0])
        proof3 = Text(r"10x - x = 9.999... - 0.999...").shift([0, .25, 0])
        proof4 = Text(r"9x = 9").shift([0, -.25, 0])
        proof5 = Text(r"x = 1").shift([0, -.75, 0])
        txt4 = Text("Therefore, 0.999... = 1").shift([0, -1.25, 0])
        
        self.play(Write(proof1))
        self.play(Write(proof2))
        self.play(Write(proof3))
        self.play(Write(proof4))
        self.play(Write(proof5))
        self.play(Write(txt4))

        self.wait(5)

        self.play(
            proof1.animate.shift([2, 2, 0]),
            proof2.animate.shift([2, 2, 0]),
            proof3.animate.shift([2, 2, 0]),
            proof4.animate.shift([2, 2, 0]),
            proof5.animate.shift([2, 2, 0]),
            txt4.animate.shift([2, 2, 0])
        )
        
        txt5 = Text("This is a perfectly sound argument, and").shift([0, -2, 0])
        txt6 = Text("IS an accepted proof in mathematics.").shift([0, -2.5, 0])
        self.play(Write(txt5))
        self.play(Write(txt6))

        self.wait(3)

        self.play(Uncreate(txt5), Uncreate(txt6))
        self.play(Uncreate(proof1), Uncreate(proof2), Uncreate(proof3), Uncreate(proof4), Uncreate(proof5), Uncreate(txt4))
        self.play(Uncreate(txt2), Uncreate(txt3))
        
        # Show that she was unconvinced and continue to tomorrow
        txt2 = Text("However, my teacher was not convinced.").shift([0, 0, 0])
        self.play(Write(txt2))

        self.wait(2)

        self.play(Uncreate(txt2))
        
        # Onto next day
        txt2 = Text("Onto the next day:")
        self.play(Write(txt2))

        self.wait(1)

        self.play(txt2.animate.shift([0, 3, 0]))
        
        txt3 = Text("The next day, I arrived at school,").shift([0, 1.5, 0])
        txt4 = Text("and was prepared with my").shift([0, 1, 0])
        txt5 = Text("INFINITE GEOMETRIC SERIES PROOF", font_size=60)
        self.play(Write(txt3))
        self.play(Write(txt4))
        self.play(Write(txt5))

        self.wait(3)

        self.play(Uncreate(txt2), Uncreate(txt3), Uncreate(txt4), Uncreate(txt5))
                # Show series proof
        txt2 = Text("We can write 0.999... as the infinite series:")
        txt3 = Text("This is true because of the following:").shift([0, -1, 0])
        self.play(Write(txt2))
        self.play(txt2.animate.shift([0, 1, 0]))

        series = Text(r"0.9 + 0.09 + 0.009 + 0.0009 + ...", font_size=48).shift([0, 0, 0])
        self.play(Write(series))

        self.wait(3)

        self.play(Write(txt3))

        self.wait(1)

        self.play(Uncreate(txt2), Uncreate(series), txt3.animate.shift([0, 3, 0]))

        # Explain why .9 = 9*(1/10)^1
        txt2 = Text("Say we have .9")
        txt4 = Text("This can be written as 9*(1/10)^1")
        txt5 = Text("Simplified, we find that 9/10 = 0.9")
        self.play(Write(txt2))
        self.play(txt2.animate.shift([0, .5, 0]))
        self.play(Write(txt4))

        self.wait(1)

        self.play(txt2.animate.shift([0, .5, 0]), txt4.animate.shift([0, .5, 0]))
        self.play(Write(txt5))

        self.wait(2)

        self.play(txt2.animate.shift([-5, -3, 0]), run_time=.5)
        self.play(txt4.animate.shift([-2.5, -3, 0]), run_time=.5)
        self.play(txt5.animate.shift([-2.25, -3, 0]), run_time=.5)

        txt6 = Text("We can continue this for all terms in the series:")
        self.play(Write(txt6))
        self.play(txt6.animate.shift([0, 3, 0]), Uncreate(txt3))
        self.play(txt2.animate.shift([5, 3, 0]), txt4.animate.shift([2.5, 3, 0]), txt5.animate.shift([2.25, 3, 0]))

        txt2_2 = Text("Say we have .09").shift([0, 1, 0])
        txt4_2 = Text("This can be written as 9*(1/10)^2").shift([0, .5, 0])
        txt5_2 = Text("Simplified, we find that 9/100 = 0.09")
        self.play(Transform(txt2, txt2_2), run_time=1)
        self.play(Transform(txt4, txt4_2), run_time=1)
        self.play(Transform(txt5, txt5_2), run_time=1)

        self.wait(1)

        self.play(Uncreate(txt2), Uncreate(txt4), Uncreate(txt5), Uncreate(txt2_2), Uncreate(txt4_2), Uncreate(txt5_2))
        self.play(txt6.animate.shift([0, 2, 0]))
        self.remove(txt6)

        # Show rewritten series
        txt2 = Text("Thus, we can rewrite the series as:").shift([0, .25, 0])
        series2 = Text(r"9*(1/10)^1 + 9*(1/10)^2 + 9*(1/10)^3 + ...", font_size=48).shift([0, -0.25, 0])
        self.play(Write(txt2))
        self.play(Write(series2))

        self.wait(3)

        self.play(Uncreate(txt2), Uncreate(series2))

        txt2 = Text("This is an infinite geometric series").shift([0, 0, 0])
        txt3 = Text("with first term a = .9").shift([0, -.5, 0])
        txt4 = Text("and common ratio r = 1/10.").shift([0, -1, 0])
        txt5 = Text("This is because we multiply by 1/10 each").shift([0, -1.5, 0])
        txt6 = Text("time we go to the next value in the series.").shift([0, -2, 0])
        self.play(Write(txt2))
        self.play(Write(txt3))
        self.play(Write(txt4))
        self.play(Write(txt5))
        self.play(Write(txt6))

        self.wait(5)

        self.play(Uncreate(txt6), Uncreate(txt5), Uncreate(txt4), Uncreate(txt3), Uncreate(txt2))

        # Tell user to look up details
        txt2 = Text("There is a lot of math behind this formula,").shift([0, .5, 0])
        txt3 = Text("so look this up if you would like to know more!").shift([0, 0, 0])
        self.play(Write(txt2))
        self.play(Write(txt3))

        self.wait(3)

        self.play(Uncreate(txt2), Uncreate(txt3))

        # Show formula application
        txt2 = Text("Using the formula to find this we end up with this:").shift([0, .5, 0])
        series3 = Text(r".999... = S = a / (1 - r) = (9/10) / (1 - 1/10) = (9/10) / (9/10) = 1", font_size=35).shift([0, 0, 0])
        self.play(Write(txt2))
        self.play(Write(series3))

        self.wait(5)

        self.play(Uncreate(txt2))
        self.play(series3.animate.shift([0, 2, 0]))
                # Highlight .999... and final result
        txt2 = Text("Note the start has .999...").shift([0, 0, 0])
        txt3 = Text("and the end results in 1.").shift([0, -.5, 0])
        txt4 = Text("And since all sides are equal,").shift([0, -1, 0])
        txt5 = Text("we find that 0.999... = 1!").shift([0, -1.5, 0])
        self.play(Write(txt2))

        dot999_group = VGroup(*series3[0:7])
        self.play(FlashAround(dot999_group, color=YELLOW))
        self.play(Write(txt3))
        self.play(FlashAround(series3[-1], color=YELLOW))
        self.play(Write(txt4))
        self.play(Write(txt5))

        self.wait(5)

        self.play(Uncreate(txt2), Uncreate(txt3), Uncreate(txt4), Uncreate(txt5), Uncreate(series3), run_time=1)

        # Conclusion
        txt2 = Text("Thus, we have proven using").shift([0, 1, 0])
        txt3 = Text("the infinite geometric series method").shift([0, 0.5, 0])
        txt4 = Text("that 0.999... = 1").shift([0, 0, 0])
        self.play(Write(txt2))
        self.play(Write(txt3))
        self.play(Write(txt4))
        self.play(FadeOut(txt2), FadeOut(txt3), FadeOut(txt4), run_time=5)
        self.wait(2)


        # SIKE! Introduce the three responses
        txt2 = Text("BUT WAIT!").shift([0, 0, 0])
        txt3 = Text("You couldve had three responses to this proof:").shift([-10, -.5, 0])
        self.add(txt3)
        self.play(GrowFromCenter(txt2), txt3.animate.shift([10, 0, 0]))
        self.play(txt2.animate.shift([0, 3, 0]), txt3.animate.shift([0, 3, 0]))

        txt4 = Text("1. You agree with this proof.").shift([0, 0, 0])
        txt5 = Text("2. You disagree with this proof.").shift([0, -.5, 0])
        txt6 = Text("3. You dont understand this proof. (Cant Decide)").shift([0, -1, 0])
        self.play(Write(txt4))
        self.play(Write(txt5))
        self.play(Write(txt6))

        self.wait(5)

        self.play(
            Uncreate(txt2),
            Uncreate(txt3),
            txt4.animate.shift([0, 1, 0]),
            txt5.animate.shift([0, -2, 0]),
            txt6.animate.shift([0, -2, 0])
        )

        # Explain each response
        txt2 = Text("If you agreed with the proof:").shift([0, 0, 0])
        txt3 = Text("Congratulations! You have accepted that 0.999... = 1").shift([0, -.5, 0])
        self.play(Write(txt2))
        self.play(Write(txt3))

        self.wait(3)

        self.play(Uncreate(txt2), Uncreate(txt3))

        txt2 = Text("If you disagreed with the proof,").shift([0, 0, 0])
        txt3 = Text("then I would encourage further research,").shift([0, -.5, 0])
        txt4_2 = Text("as this is a well established mathematical fact.").shift([0, -1, 0])
        self.play(Write(txt2))
        self.play(txt4.animate.shift([0, -3, 0]), txt5.animate.shift([0, 3.5, 0]))
        self.play(Write(txt3))
        self.play(Write(txt4_2))

        self.wait(3)

        self.play(Uncreate(txt2), Uncreate(txt3), Uncreate(txt4_2))

        txt2 = Text("If you didnt understand the proof,").shift([0, 0, 0])
        txt3 = Text("Then you are in luck, because I have another").shift([0, -.5, 0])
        txt4_2 = Text("valid, easier proof to show you!").shift([0, -1, 0])
        self.play(Write(txt2))
        self.play(txt6.animate.shift([0, 4, 0]), txt5.animate.shift([0, -3.5, 0]))
        self.play(Write(txt3))
        self.play(Write(txt4_2))

        self.wait(3)

        self.play(Uncreate(txt2), Uncreate(txt3), Uncreate(txt4_2), txt6.animate.shift([0, -4, 0]))


        self.play(Uncreate(txt4), Uncreate(txt5), Uncreate(txt6))
        # Proof 2: Fractions of 9
        txt2 = Text("Proof 2:").shift([0, 0, 0])
        txt3 = Text("Lets take 1/9").shift([0, -.5, 0])
        self.play(Write(txt2))
        self.play(Write(txt3))

        self.wait(0.5)

        txt4 = Text("1/9 = 0.111...").shift([0, 0, 0])
        self.play(Uncreate(txt2), txt3.animate.shift([0, 2, 0]))
        self.play(Write(txt4))

        self.wait(2)

        txt5 = Text("Lets also take 2/9").shift([0, .5, 0])
        self.play(Write(txt5))

        self.wait(1)

        self.play(txt3.animate.shift([0, 1, 0]), txt5.animate.shift([0, 1.5, 0]))

        txt6 = Text("2/9 = 0.222...").shift([0, -.5, 0])
        self.play(Write(txt6))
        self.play(Uncreate(txt3), Uncreate(txt5))

        txt2 = Text("Lets continue this for all fractions of 9:").shift([0, 2, 0])
        self.play(Write(txt2))

        self.wait(1)

        self.play(Uncreate(txt2))

        txt_three = Text("3/9 = 0.333...").shift([0, -1, 0])
        txt_four = Text("4/9 = 0.444...").shift([0, -1.5, 0])
        txt_five = Text("5/9 = 0.555...").shift([0, -2, 0])
        txt_six = Text("6/9 = 0.666...").shift([0, -2.5, 0])
        txt_seven = Text("7/9 = 0.777...").shift([0, -3, 0])
        txt_eight = Text("8/9 = 0.888...").shift([0, -3.5, 0])
        self.play(Write(txt_three), Write(txt_four), Write(txt_five), Write(txt_six), Write(txt_seven), Write(txt_eight))

        self.play(
            txt4.animate.shift([0, 1.75, 0]),
            txt6.animate.shift([0, 1.75, 0]),
            txt_three.animate.shift([0, 1.75, 0]),
            txt_four.animate.shift([0, 1.75, 0]),
            txt_five.animate.shift([0, 1.75, 0]),
            txt_six.animate.shift([0, 1.75, 0]),
            txt_seven.animate.shift([0, 1.75, 0]),
            txt_eight.animate.shift([0, 1.75, 0])
        )
        self.wait(2)

        txt2 = Text("Using this, we KNOW that 9/9 = 0.999...").shift([0, 3, 0])
        self.play(Write(txt2))

        self.wait(1)

        txt3 = Text("9/9 = 0.999...").shift([0, -2.25, 0])
        self.play(Write(txt3))
        self.play(Uncreate(txt2))

        txt2 = Text("But we also KNOW that 9/9 = 1").shift([0, 3, 0])
        self.play(Write(txt2))

        txt3_2 = Text("9/9 = 0.999... = 1").shift([0, -2.25, 0])
        self.play(Uncreate(txt3), Write(txt3_2), run_time=1)

        self.wait(2)

        self.play(
            Uncreate(txt4), Uncreate(txt6), Uncreate(txt_three), Uncreate(txt_four), Uncreate(txt_five),
            Uncreate(txt_six), Uncreate(txt_seven), Uncreate(txt_eight), Uncreate(txt2), txt3_2.animate.shift([0, 3, 0])
        )

        txt2 = Text("Thus, 0.999... = 1").shift([0, 0, 0])

        self.play(Write(txt2))

        self.play(FadeOut(txt2), FadeOut(txt3_2), run_time=5)


        # Proof 3: Rational number explanation
        txt2 = Text("Onto proof 3:").shift([0, 0, 0])
        txt3 = Text("This one is pretty easy to understand,").shift([0, -0, 0])
        txt4 = Text("and doesnt include any equations at all!").shift([0, -0, 0])
        self.play(Write(txt2))
        self.play(txt2.animate.shift([0, .5, 0]), run_time=.75)
        self.play(Write(txt3))
        self.play(txt2.animate.shift([0, .5, 0]), txt3.animate.shift([0, .5, 0]), run_time=.75)
        self.play(Write(txt4))

        self.wait(3)

        self.play(Uncreate(txt2), Uncreate(txt3), Uncreate(txt4))

        txt2 = Text("A rational number is defined as a number").shift([0, 1, 0])
        txt3 = Text("that repeats forever with a pattern (.333...)").shift([0, 0.5, 0])
        txt4 = Text("(or terminates, aka repeating 0s)").shift([0, 0, 0])
        self.play(Write(txt2))
        self.play(Write(txt3))
        self.play(Write(txt4))

        self.wait(3)

        self.play(Uncreate(txt2), Uncreate(txt3), Uncreate(txt4))

        txt2 = Text("Since 0.999... repeats forever with 9s,").shift([0, 1, 0])
        txt3 = Text("it is classified as a rational number.").shift([0, 0.5, 0])
        self.play(Write(txt2))
        self.play(Write(txt3))

        self.wait(3)

        self.play(Uncreate(txt2), Uncreate(txt3))

        txt2 = Text("Another rule of RATIOnals,").shift([0, 1, 0])
        txt3 = Text("is that they can be expressed as a RATIO").shift([0, 0.5, 0])
        self.play(Write(txt2))
        self.play(Write(txt3))

        self.wait(3)

        self.play(txt2.animate.shift([0, 2, 0]), txt3.animate.shift([0, 2, 0]))

        txt4 = Text("A ratio is simply a fraction!").shift([0, 0, 0])
        self.play(Write(txt4))

        self.wait(1)

        self.play(txt4.animate.shift([0, 2, 0]))

        txt5 = Text("Now, to the people who do not believe").shift([0, .5, 0])
        txt6 = Text("that 0.999... = 1,").shift([0, 0, 0])
        txt7 = Text("I ask you this:").shift([0, -.5, 0])
        txt8 = Text("What ratio expresses .999...?", color=BLUE, font_size=75).shift([0, 0, 0])

        self.play(Write(txt5), Uncreate(txt2))
        self.play(Write(txt6), Uncreate(txt3))
        self.play(Write(txt7), Uncreate(txt4))

        self.wait(1)

        self.play(Write(txt8), Uncreate(txt5), Uncreate(txt6), Uncreate(txt7))

        self.wait(3)

        self.play(Uncreate(txt8))


        # Recall earlier proof
        txt2 = Text("If you remember back to the earlier proof, we defined that").shift([0, .25, 0])
        txt3 = Text("9/9 (A RATIOnal) = 0.999... (A RATIOnal)").shift([0, -.25, 0])
        self.play(Write(txt2))
        self.play(Write(txt3))
        self.wait(3)
        self.play(FadeOut(txt2), FadeOut(txt3), run_time=5)


        # End of lesson
        txt2 = Text("Anywho, thats all for today!").shift([0, .5, 0])
        txt3 = Text("If you disagree with all of these proofs(somehow),").shift([0, 0, 0])
        txt4 = Text("Comment below your-counter proof, and I'll cover it!").shift([0, -.5, 0])

        self.play(Write(txt2))
        self.wait(0.5)
        self.play(Write(txt3))
        self.wait(0.5)
        self.play(Write(txt4))
        #self.remove(txt2, txt3, txt4, txt5, txt6, txt7, txt8, txt4_2, txt_three, txt_four, txt_five, txt_six, txt_seven, txt_eight)

        self.embed()
