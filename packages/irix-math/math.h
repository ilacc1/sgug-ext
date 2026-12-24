#ifndef _SGUG_IRIX_MATH_H
#define _SGUG_IRIX_MATH_H
#include_next <math.h>
/* IRIX 6.5 exports C99 float and long double math in libm and libc. */
/* System math.h predates C99 and declares only double versions. */
/* Declarations below were verified present via nm minus D. */
/* Qt 5.13.2 bundled tinycbor needs INFINITY and NAN. */
/* IRIX system math.h provides HUGE_VAL only. */
/* Compiler builtins keep this header link free. */
#ifndef INFINITY
#define INFINITY (__builtin_huge_val())
#endif
#ifndef NAN
#define NAN (__builtin_nanf(""))
#endif
#ifndef HUGE_VALF
#define HUGE_VALF (__builtin_huge_valf())
#endif
#ifndef HUGE_VALL
#define HUGE_VALL (__builtin_huge_vall())
#endif
#ifdef __cplusplus
extern "C" {
#endif
extern float acoshf(float);
extern long double acoshl(long double);
extern float asinhf(float);
extern long double asinhl(long double);
extern float atanhf(float);
extern long double atanhl(long double);
extern float cbrtf(float);
extern long double cbrtl(long double);
extern float copysignf(float, float);
extern float erff(float);
extern float erfcf(float);
extern double exp2(double);
extern float exp2f(float);
extern long double exp2l(long double);
extern long double expm1l(long double);
extern double fdim(double, double);
extern float fdimf(float, float);
extern long double fdiml(long double, long double);
extern double fma(double, double, double);
extern float fmaf(float, float, float);
extern long double fmal(long double, long double, long double);
extern double fmax(double, double);
extern float fmaxf(float, float);
extern long double fmaxl(long double, long double);
extern double fmin(double, double);
extern float fminf(float, float);
extern long double fminl(long double, long double);
extern int ilogbf(float);
extern int ilogbl(long double);
extern float lgammaf(float);
extern double log2(double);
extern float log2f(float);
extern long double log2l(long double);
extern float logbf(float);
extern long lrint(double);
extern long lrintf(float);
extern long lrintl(long double);
extern long long llrint(double);
extern long long llrintf(float);
extern long long llrintl(long double);
extern long lround(double);
extern long lroundf(float);
extern long lroundl(long double);
extern long long llround(double);
extern long long llroundf(float);
extern long long llroundl(long double);
extern double nan(const char *);
extern float nanf(const char *);
extern long double nanl(const char *);
extern double nearbyint(double);
extern float nearbyintf(float);
extern long double nearbyintl(long double);
extern float nextafterf(float, float);
extern double nexttoward(double, long double);
extern float nexttowardf(float, long double);
extern long double nexttowardl(long double, long double);
extern double remquo(double, double, int *);
extern float remquof(float, float, int *);
extern long double remquol(long double, long double, int *);
extern double round(double);
extern float roundf(float);
extern long double roundl(long double);
extern double scalbn(double, int);
extern float scalbnf(float, int);
extern long double scalbnl(long double, int);
extern double scalbln(double, long);
extern float scalblnf(float, long);
extern long double scalblnl(long double, long);
extern double tgamma(double);
extern float tgammaf(float);
extern long double tgammal(long double);
extern float remainderf(float, float);
extern long double remainderl(long double, long double);
extern float rintf(float);
typedef float float_t;
typedef double double_t;
#ifdef __cplusplus
}
#endif
#endif
