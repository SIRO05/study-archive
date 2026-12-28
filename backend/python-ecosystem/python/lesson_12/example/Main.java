package example;

public class Main {
    public static void main(String[] args) {
        MathUtils math = new MathUtils();

        System.out.println(math.add(10, 20));       // 30 chiqadi
        System.out.println(math.add(4.5, 3.2));     // 7.7 chiqadi
        System.out.println(math.add(10, 20, 30));   // 60 chiqadi
    }
}


// cd ..
// javac lesson_12/*.java
// java lesson_12.Main
