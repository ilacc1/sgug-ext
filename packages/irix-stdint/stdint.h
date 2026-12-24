/* IRIX 6.5 C99 stdint header.
   No system stdint.h ships here, RSE expects one to exist.
   This central copy unblocks C99 builds that need exact width types.
   Values below were verified by compile probes on n32. */
#ifndef _SGUG_IRIX_STDINT_H
#define _SGUG_IRIX_STDINT_H

#include <sgidefs.h>

/* Exact width types match SGI ABI sizes from probes. */
typedef signed char int8_t;
typedef short int16_t;
typedef int int32_t;
__extension__ typedef long long int64_t;
typedef unsigned char uint8_t;
typedef unsigned short uint16_t;
typedef unsigned int uint32_t;
__extension__ typedef unsigned long long uint64_t;

/* Smallest type holding the width. No narrower SGI type exists. */
typedef int8_t int_least8_t;
typedef int16_t int_least16_t;
typedef int32_t int_least32_t;
__extension__ typedef long long int_least64_t;
typedef uint8_t uint_least8_t;
typedef uint16_t uint_least16_t;
typedef uint32_t uint_least32_t;
__extension__ typedef unsigned long long uint_least64_t;

/* Fastest type holding the width. Exact width is safe on MIPS. */
typedef int8_t int_fast8_t;
typedef int16_t int_fast16_t;
typedef int32_t int_fast32_t;
__extension__ typedef long long int_fast64_t;
typedef uint8_t uint_fast8_t;
typedef uint16_t uint_fast16_t;
typedef uint32_t uint_fast32_t;
__extension__ typedef unsigned long long uint_fast64_t;

/* Widest signed and unsigned types. Matches SGI 64 bit type. */
__extension__ typedef long long intmax_t;
__extension__ typedef unsigned long long uintmax_t;

/* Pointer sized types. Long matches pointer size in all SGI ABIs. */
typedef long intptr_t;
typedef unsigned long uintptr_t;

/* Limits follow system inttypes.h style with plain values. */
#define INT8_MIN (-127-1)
#define INT8_MAX (127)
#define UINT8_MAX (255u)
#define INT16_MIN (-32767-1)
#define INT16_MAX (32767)
#define UINT16_MAX (65535u)
#define INT32_MIN (-2147483647-1)
#define INT32_MAX (2147483647)
#define UINT32_MAX (4294967295u)
#define INT64_MIN (-9223372036854775807LL-1)
#define INT64_MAX (9223372036854775807LL)
#define UINT64_MAX (18446744073709551615uLL)
#define INT_LEAST8_MIN (-127-1)
#define INT_LEAST8_MAX (127)
#define UINT_LEAST8_MAX (255u)
#define INT_LEAST16_MIN (-32767-1)
#define INT_LEAST16_MAX (32767)
#define UINT_LEAST16_MAX (65535u)
#define INT_LEAST32_MIN (-2147483647-1)
#define INT_LEAST32_MAX (2147483647)
#define UINT_LEAST32_MAX (4294967295u)
#define INT_LEAST64_MIN (-9223372036854775807LL-1)
#define INT_LEAST64_MAX (9223372036854775807LL)
#define UINT_LEAST64_MAX (18446744073709551615uLL)
#define INT_FAST8_MIN (-127-1)
#define INT_FAST8_MAX (127)
#define UINT_FAST8_MAX (255u)
#define INT_FAST16_MIN (-32767-1)
#define INT_FAST16_MAX (32767)
#define UINT_FAST16_MAX (65535u)
#define INT_FAST32_MIN (-2147483647-1)
#define INT_FAST32_MAX (2147483647)
#define UINT_FAST32_MAX (4294967295u)
#define INT_FAST64_MIN (-9223372036854775807LL-1)
#define INT_FAST64_MAX (9223372036854775807LL)
#define UINT_FAST64_MAX (18446744073709551615uLL)
#define INTMAX_MIN (-9223372036854775807LL-1)
#define INTMAX_MAX (9223372036854775807LL)
#define UINTMAX_MAX (18446744073709551615uLL)

/* Pointer sized limits change with ABI. Long is 32 bit on n32. */
#if _MIPS_SZLONG == 32
#define INTPTR_MIN (-2147483647-1)
#define INTPTR_MAX (2147483647)
#define UINTPTR_MAX (4294967295u)
#else
#define INTPTR_MIN (-9223372036854775807LL-1)
#define INTPTR_MAX (9223372036854775807LL)
#define UINTPTR_MAX (18446744073709551615uLL)
#endif

/* Ptrdiff matches int on 32 bit ABIs, 64 bit type on 64 bit ABIs. */
#if _MIPS_SZLONG == 32
#define PTRDIFF_MIN (-2147483647-1)
#define PTRDIFF_MAX (2147483647)
#else
#define PTRDIFF_MIN (-9223372036854775807LL-1)
#define PTRDIFF_MAX (9223372036854775807LL)
#endif

/* Size is unsigned int on 32 bit ABIs, unsigned long on 64 bit. */
#if _MIPS_SZLONG == 32
#define SIZE_MAX (4294967295u)
#else
#define SIZE_MAX (18446744073709551615uLL)
#endif

/* Wchar is long on 32 bit ABIs and int32 on 64 bit, both 32 bit signed. */
#define WCHAR_MIN (-2147483647-1)
#define WCHAR_MAX (2147483647)
#define WINT_MIN (-2147483647-1)
#define WINT_MAX (2147483647)

/* Sig atomic is int on all IRIX modes, so plain 32 bit signed limits. */
#define SIG_ATOMIC_MIN (-2147483647-1)
#define SIG_ATOMIC_MAX (2147483647)

/* Constant macros are cast free so they work in hash if lines. */
#define INT8_C(c) c
#define UINT8_C(c) c ## u
#define INT16_C(c) c
#define UINT16_C(c) c ## u
#define INT32_C(c) c
#define UINT32_C(c) c ## u
#define INT64_C(c) c ## LL
#define UINT64_C(c) c ## ULL
#define INTMAX_C(c) c ## LL
#define UINTMAX_C(c) c ## ULL

#endif
