#include <stdio.h>
int main ()
{
    int age;
    float marks;
    char grade;
    char name[30];

    printf("Enter your age :");
    scanf("%d", &age);

    printf("Enter your marks: ");
    scanf("%f", &marks);

    printf("Enter your grade: ");
    scanf(" %c", &grade);

    printf("Enter your name: ");
    scanf("%29s", name);

    printf("\nName: %s", name);
    printf("\nAge: %d", age);
    printf("\nMarks: %.2f", marks);
    printf("\nGrade: %c", grade);

    return 0;
}
