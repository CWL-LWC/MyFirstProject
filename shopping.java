import java.util.Scanner;
public class shopping {
    static void main() {
        Scanner input=new Scanner(System.in);
        System.out.println("请输入会员本月的消费记录");
        /*用for循环控制输出1-5*/
        double[]prices=new double[5];
        double total=0.0;
        for (int i = 0; i < 5; i++) {
            System.out.print("请输入第"+(i+1)+"笔购物金额：");
            double price= input.nextDouble();
            prices[i]=price;
            total+=price;
        }
        System.out.println("序号\t\t\t\t金额（元）");
        for (int i = 0; i < 5; i++) {
            System.out.println(i+"\t\t\t\t"+prices[i]);
        }
        System.out.println(("总金额\t\t\t\t"+total));
        System.out.println("20252302431507陈汶琳");



    }

}
