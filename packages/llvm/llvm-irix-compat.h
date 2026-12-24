#ifndef LLVM_IRIX_COMPAT_H
#define LLVM_IRIX_COMPAT_H

#ifdef __sgi
#include <stdint.h>
#include <stddef.h>
#include <string.h>
#include <stdlib.h>
#include <stdio.h>
#include <limits.h>

#ifndef PRId8
#define PRId8 "d"
#endif
#ifndef PRIi8
#define PRIi8 "i"
#endif
#ifndef PRIu8
#define PRIu8 "u"
#endif
#ifndef PRIx8
#define PRIx8 "x"
#endif
#ifndef PRIX8
#define PRIX8 "X"
#endif
#ifndef PRId16
#define PRId16 "d"
#endif
#ifndef PRIi16
#define PRIi16 "i"
#endif
#ifndef PRIu16
#define PRIu16 "u"
#endif
#ifndef PRIx16
#define PRIx16 "x"
#endif
#ifndef PRIX16
#define PRIX16 "X"
#endif
#ifndef PRId32
#define PRId32 "d"
#endif
#ifndef PRIi32
#define PRIi32 "i"
#endif
#ifndef PRIu32
#define PRIu32 "u"
#endif
#ifndef PRIx32
#define PRIx32 "x"
#endif
#ifndef PRIX32
#define PRIX32 "X"
#endif
#ifndef PRId64
#define PRId64 "lld"
#endif
#ifndef PRIi64
#define PRIi64 "lli"
#endif
#ifndef PRIu64
#define PRIu64 "llu"
#endif
#ifndef PRIx64
#define PRIx64 "llx"
#endif
#ifndef PRIX64
#define PRIX64 "llX"
#endif
#ifndef PRIdPTR
#define PRIdPTR "ld"
#endif
#ifndef PRIiPTR
#define PRIiPTR "li"
#endif
#ifndef PRIuPTR
#define PRIuPTR "lu"
#endif
#ifndef PRIxPTR
#define PRIxPTR "lx"
#endif
#ifndef PRIXPTR
#define PRIXPTR "lX"
#endif
#ifndef PRIdMAX
#define PRIdMAX "lld"
#endif
#ifndef PRIuMAX
#define PRIuMAX "llu"
#endif
#ifndef PRIxMAX
#define PRIxMAX "llx"
#endif
#ifndef PRIXMAX
#define PRIXMAX "llX"
#endif

static inline size_t llvm_irix_strnlen(const char *s, size_t maxlen) {
  size_t n = 0;
  while (n < maxlen && s[n] != '\0') {
    n++;
  }
  return n;
}
#ifndef strnlen
#define strnlen llvm_irix_strnlen
#endif

static inline char *llvm_irix_strsep(char **stringp, const char *delim) {
  char *s = *stringp;
  if (s == NULL) {
    return NULL;
  }
  char *p = strpbrk(s, delim);
  if (p != NULL) {
    *p = '\0';
    *stringp = p + 1;
  } else {
    *stringp = NULL;
  }
  return s;
}
#ifndef strsep
#define strsep llvm_irix_strsep
#endif

static inline char *llvm_irix_strsignal(int sig) {
  static char buf[32];
  snprintf(buf, sizeof(buf), "signal %d", sig);
  return buf;
}
#ifndef strsignal
#define strsignal llvm_irix_strsignal
#endif

#ifdef __cplusplus
#ifdef isnan
#undef isnan
#endif
#ifdef isinf
#undef isinf
#endif
#ifdef isfinite
#undef isfinite
#endif
namespace std {
inline bool isnan(double x) { return __builtin_isnan(x); }
inline bool isnan(float x) { return __builtin_isnan(x); }
inline bool isnan(long double x) { return __builtin_isnan(x); }
inline bool isinf(double x) { return __builtin_isinf(x); }
inline bool isinf(float x) { return __builtin_isinf(x); }
inline bool isinf(long double x) { return __builtin_isinf(x); }
inline bool isfinite(double x) { return __builtin_isfinite(x); }
inline bool isfinite(float x) { return __builtin_isfinite(x); }
inline bool isfinite(long double x) { return __builtin_isfinite(x); }
}
#endif

#endif
#endif
