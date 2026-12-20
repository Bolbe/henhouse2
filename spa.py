import math
import copy

SUN_RADIUS = 0.26667

L_COUNT = 6
B_COUNT = 2
R_COUNT = 5
Y_COUNT = 63

TERM_A = 0
TERM_B = 1
TERM_C = 2

TERM_X0 = 0
TERM_X1 = 1
TERM_X2 = 2
TERM_X3 = 3
TERM_X4 = 4
TERM_X_COUNT = 5

TERM_PSI_A = 0
TERM_PSI_B = 1
TERM_EPS_C = 2
TERM_EPS_D = 3

JD_MINUS = 0
JD_ZERO = 1
JD_PLUS = 2
JD_COUNT = 3

SUN_TRANSIT = 0
SUN_RISE = 1
SUN_SET = 2
SUN_COUNT = 3

TERM_Y_COUNT = TERM_X_COUNT

l_subcount = (64,34,20,7,3,1)
b_subcount = (5,2)
r_subcount = (40,10,6,2,1)

L_TERMS = (
            ((175347046.0, 0.0, 0.0),
            (3341656.0,4.6692568,6283.07585),
            (34894.0,4.6261,12566.1517),
            (3497.0,2.7441,5753.3849),
            (3418.0,2.8289,3.5231),
            (3136.0,3.6277,77713.7715),
            (2676.0,4.4181,7860.4194),
            (2343.0,6.1352,3930.2097),
            (1324.0,0.7425,11506.7698),
            (1273.0,2.0371,529.691),
            (1199.0,1.1096,1577.3435),
            (990.0,5.233,5884.927),
            (902.0,2.045,26.298),
            (857.0,3.508,398.149),
            (780.0,1.179,5223.694),
            (753.0,2.533,5507.553),
            (505.0,4.583,18849.228),
            (492.0,4.205,775.523),
            (357.0,2.92,0.067),
            (317.0,5.849,11790.629),
            (284.0,1.899,796.298),
            (271.0,0.315,10977.079),
            (243.0,0.345,5486.778),
            (206.0,4.806,2544.314),
            (205.0,1.869,5573.143),
            (202.0,2.458,6069.777),
            (156.0,0.833,213.299),
            (132.0,3.411,2942.463),
            (126.0,1.083,20.775),
            (115.0,0.645,0.98),
            (103.0,0.636,4694.003),
            (102.0,0.976,15720.839),
            (102.0,4.267,7.114),
            (99.0,6.21,2146.17),
            (98.0,0.68,155.42),
            (86.0,5.98,161000.69),
            (85.0,1.3,6275.96),
            (85.0,3.67,71430.7),
            (80.0,1.81,17260.15),
            (79.0,3.04,12036.46),
            (75.0,1.76,5088.63),
            (74.0,3.5,3154.69),
            (74.0,4.68,801.82),
            (70.0,0.83,9437.76),
            (62.0,3.98,8827.39),
            (61.0,1.82,7084.9),
            (57.0,2.78,6286.6),
            (56.0,4.39,14143.5),
            (56.0,3.47,6279.55),
            (52.0,0.19,12139.55),
            (52.0,1.33,1748.02),
            (51.0,0.28,5856.48),
            (49.0,0.49,1194.45),
            (41.0,5.37,8429.24),
            (41.0,2.4,19651.05),
            (39.0,6.17,10447.39),
            (37.0,6.04,10213.29),
            (37.0,2.57,1059.38),
            (36.0,1.71,2352.87),
            (36.0,1.78,6812.77),
            (33.0,0.59,17789.85),
            (30.0,0.44,83996.85),
            (30.0,2.74,1349.87),
            (25.0,3.16,4690.48)),
            
            ((628331966747.0,0.0,0.0),
            (206059.0,2.678235,6283.07585),
            (4303.0,2.6351,12566.1517),
            (425.0,1.59,3.523),
            (119.0,5.796,26.298),
            (109.0,2.966,1577.344),
            (93.0,2.59,18849.23),
            (72.0,1.14,529.69),
            (68.0,1.87,398.15),
            (67.0,4.41,5507.55),
            (59.0,2.89,5223.69),
            (56.0,2.17,155.42),
            (45.0,0.4,796.3),
            (36.0,0.47,775.52),
            (29.0,2.65,7.11),
            (21.0,5.34,0.98),
            (19.0,1.85,5486.78),
            (19.0,4.97,213.3),
            (17.0,2.99,6275.96),
            (16.0,0.03,2544.31),
            (16.0,1.43,2146.17),
            (15.0,1.21,10977.08),
            (12.0,2.83,1748.02),
            (12.0,3.26,5088.63),
            (12.0,5.27,1194.45),
            (12.0,2.08,4694.0),
            (11.0,0.77,553.57),
            (10.0,1.3,6286.6),
            (10.0,4.24,1349.87),
            (9.0,2.7,242.73),
            (9.0,5.64,951.72),
            (8.0,5.3,2352.87),
            (6.0,2.65,9437.76),
            (6.0,4.67,4690.48)),
            
            ((52919.0,0.0,0.0),
            (8720.0,1.0721,6283.0758),
            (309.0,0.867,12566.152),
            (27.0,0.05,3.52),
            (16.0,5.19,26.3),
            (16.0,3.68,155.42),
            (10.0,0.76,18849.23),
            (9.0,2.06,77713.77),
            (7.0,0.83,775.52),
            (5.0,4.66,1577.34),
            (4.0,1.03,7.11),
            (4.0,3.44,5573.14),
            (3.0,5.14,796.3),
            (3.0,6.05,5507.55),
            (3.0,1.19,242.73),
            (3.0,6.12,529.69),
            (3.0,0.31,398.15),
            (3.0,2.28,553.57),
            (2.0,4.38,5223.69),
            (2.0,3.75,0.98)),
            
            ((289.0,5.844,6283.076),
            (35.0,0.0,0.0),
            (17.0,5.49,12566.15),
            (3.0,5.2,155.42),
            (1.0,4.72,3.52),
            (1.0,5.3,18849.23),
            (1.0,5.97,242.73)),
            
            ((114.0,3.142,0.0),
            (8.0,4.13,6283.08),
            (1.0,3.84,12566.15)),
            
            ((1.0, 3.14, 0.0),())
        )

B_TERMS = (
            ((280.0,3.199,84334.662),
            (102.0,5.422,5507.553),
            (80.0,3.88,5223.69),
            (44.0,3.7,2352.87),
            (32.0,4.0,1577.34)),
            
            ((9.0,3.9,5507.55),
            (6.0,1.73,5223.69))
        )
        
R_TERMS = (
            ((100013989.0,0.0,0.0),
            (1670700.0,3.0984635,6283.07585),
            (13956.0,3.05525,12566.1517),
            (3084.0,5.1985,77713.7715),
            (1628.0,1.1739,5753.3849),
            (1576.0,2.8469,7860.4194),
            (925.0,5.453,11506.77),
            (542.0,4.564,3930.21),
            (472.0,3.661,5884.927),
            (346.0,0.964,5507.553),
            (329.0,5.9,5223.694),
            (307.0,0.299,5573.143),
            (243.0,4.273,11790.629),
            (212.0,5.847,1577.344),
            (186.0,5.022,10977.079),
            (175.0,3.012,18849.228),
            (110.0,5.055,5486.778),
            (98.0,0.89,6069.78),
            (86.0,5.69,15720.84),
            (86.0,1.27,161000.69),
            (65.0,0.27,17260.15),
            (63.0,0.92,529.69),
            (57.0,2.01,83996.85),
            (56.0,5.24,71430.7),
            (49.0,3.25,2544.31),
            (47.0,2.58,775.52),
            (45.0,5.54,9437.76),
            (43.0,6.01,6275.96),
            (39.0,5.36,4694.0),
            (38.0,2.39,8827.39),
            (37.0,0.83,19651.05),
            (37.0,4.9,12139.55),
            (36.0,1.67,12036.46),
            (35.0,1.84,2942.46),
            (33.0,0.24,7084.9),
            (32.0,0.18,5088.63),
            (32.0,1.78,398.15),
            (28.0,1.21,6286.6),
            (28.0,1.9,6279.55),
            (26.0,4.59,10447.39)),
            
            ((103019.0,1.10749,6283.07585),
            (1721.0,1.0644,12566.1517),
            (702.0,3.142,0.0),
            (32.0,1.02,18849.23),
            (31.0,2.84,5507.55),
            (25.0,1.32,5223.69),
            (18.0,1.42,1577.34),
            (10.0,5.91,10977.08),
            (9.0,1.42,6275.96),
            (9.0,0.27,5486.78)),
            
            ((4359.0,5.7846,6283.0758),
            (124.0,5.579,12566.152),
            (12.0,3.14,0.0),
            (9.0,3.63,77713.77),
            (6.0,1.87,5573.14),
            (3.0,5.47,18849.23)),

            ((145.0,4.273,6283.076),
            (7.0,3.92,12566.15)),
            
            ((4.0,2.56,6283.08),())
        )   
        
Y_TERMS = (
            (0,0,0,0,1),
            (-2,0,0,2,2),
            (0,0,0,2,2),
            (0,0,0,0,2),
            (0,1,0,0,0),
            (0,0,1,0,0),
            (-2,1,0,2,2),
            (0,0,0,2,1),
            (0,0,1,2,2),
            (-2,-1,0,2,2),
            (-2,0,1,0,0),
            (-2,0,0,2,1),
            (0,0,-1,2,2),
            (2,0,0,0,0),
            (0,0,1,0,1),
            (2,0,-1,2,2),
            (0,0,-1,0,1),
            (0,0,1,2,1),
            (-2,0,2,0,0),
            (0,0,-2,2,1),
            (2,0,0,2,2),
            (0,0,2,2,2),
            (0,0,2,0,0),
            (-2,0,1,2,2),
            (0,0,0,2,0),
            (-2,0,0,2,0),
            (0,0,-1,2,1),
            (0,2,0,0,0),
            (2,0,-1,0,1),
            (-2,2,0,2,2),
            (0,1,0,0,1),
            (-2,0,1,0,1),
            (0,-1,0,0,1),
            (0,0,2,-2,0),
            (2,0,-1,2,1),
            (2,0,1,2,2),
            (0,1,0,2,2),
            (-2,1,1,0,0),
            (0,-1,0,2,2),
            (2,0,0,2,1),
            (2,0,1,0,0),
            (-2,0,2,2,2),
            (-2,0,1,2,1),
            (2,0,-2,0,1),
            (2,0,0,0,1),
            (0,-1,1,0,0),
            (-2,-1,0,2,1),
            (-2,0,0,0,1),
            (0,0,2,2,1),
            (-2,0,2,0,1),
            (-2,1,0,2,1),
            (0,0,1,-2,0),
            (-1,0,1,0,0),
            (-2,1,0,0,0),
            (1,0,0,0,0),
            (0,0,1,2,0),
            (0,0,-2,2,2),
            (-1,-1,1,0,0),
            (0,1,1,0,0),
            (0,-1,1,2,2),
            (2,-1,-1,2,2),
            (0,0,3,2,2),
            (2,-1,0,2,2)
        )

PE_TERMS = (
            (-171996.0,-174.2,92025.0,8.9),
            (-13187.0,-1.6,5736.0,-3.1),
            (-2274.0,-0.2,977.0,-0.5),
            (2062.0,0.2,-895.0,0.5),
            (1426.0,-3.4,54.0,-0.1),
            (712.0,0.1,-7.0,0.0),
            (-517.0,1.2,224.0,-0.6),
            (-386.0,-0.4,200.0,0.0),
            (-301.0,0.0,129.0,-0.1),
            (217.0,-0.5,-95.0,0.3),
            (-158.0,0.0,0.0,0.0),
            (129.0,0.1,-70.0,0.0),
            (123.0,0.0,-53.0,0.0),
            (63.0,0.0,0.0,0.0),
            (63.0,0.1,-33.0,0.0),
            (-59.0,0.0,26.0,0.0),
            (-58.0,-0.1,32.0,0.0),
            (-51.0,0.0,27.0,0.0),
            (48.0,0.0,0.0,0.0),
            (46.0,0.0,-24.0,0.0),
            (-38.0,0.0,16.0,0.0),
            (-31.0,0.0,13.0,0.0),
            (29.0,0.0,0.0,0.0),
            (29.0,0.0,-12.0,0.0),
            (26.0,0.0,0.0,0.0),
            (-22.0,0.0,0.0,0.0),
            (21.0,0.0,-10.0,0.0),
            (17.0,-0.1,0.0,0.0),
            (16.0,0.0,-8.0,0.0),
            (-16.0,0.1,7.0,0.0),
            (-15.0,0.0,9.0,0.0),
            (-13.0,0.0,7.0,0.0),
            (-12.0,0.0,6.0,0.0),
            (11.0,0.0,0.0,0.0),
            (-10.0,0.0,5.0,0.0),
            (-8.0,0.0,3.0,0.0),
            (7.0,0.0,-3.0,0.0),
            (-7.0,0.0,0.0,0.0),
            (-7.0,0.0,3.0,0.0),
            (-7.0,0.0,3.0,0.0),
            (6.0,0.0,0.0,0.0),
            (6.0,0.0,-3.0,0.0),
            (6.0,0.0,-3.0,0.0),
            (-6.0,0.0,3.0,0.0),
            (-6.0,0.0,3.0,0.0),
            (5.0,0.0,0.0,0.0),
            (-5.0,0.0,3.0,0.0),
            (-5.0,0.0,3.0,0.0),
            (-5.0,0.0,3.0,0.0),
            (4.0,0.0,0.0,0.0),
            (4.0,0.0,0.0,0.0),
            (4.0,0.0,0.0,0.0),
            (-4.0,0.0,0.0,0.0),
            (-4.0,0.0,0.0,0.0),
            (-4.0,0.0,0.0,0.0),
            (3.0,0.0,0.0,0.0),
            (-3.0,0.0,0.0,0.0),
            (-3.0,0.0,0.0,0.0),
            (-3.0,0.0,0.0,0.0),
            (-3.0,0.0,0.0,0.0),
            (-3.0,0.0,0.0,0.0),
            (-3.0,0.0,0.0,0.0),
            (-3.0,0.0,0.0,0.0)
        )
    
class Data:

    # Input data
    #####################################################################################
    year = 2022          # 4-digit year,      valid range: -2000 to 6000, error code: 1
    month = 5         # 2-digit month,         valid range: 1 to  12,  error code: 2
    day = 1           # 2-digit day,           valid range: 1 to  31,  error code: 3
    hour = 12          # Observer local hour,   valid range: 0 to  24,  error code: 4
    minute = 0        # Observer local minute, valid range: 0 to  59,  error code: 5
    second = 0.0     # Observer local second, valid range: 0 to <60,  error code: 6

    latitude = 40.689517   # Observer latitude (negative south of equator)
    # valid range: -90   to   90 degrees, error code: 10

    longitude = -74.044866  # Observer longitude (negative west of Greenwich)
    # valid range: -180  to  180 degrees, error code: 9

    delta_ut1 = 0.0  # Fractional second difference between UTC and UT which is used
                            # to adjust UTC for earth's irregular rotation rate and is derived
                            # from observation only and is reported in this bulletin:
                            # http://maia.usno.navy.mil/ser7/ser7.dat,
                            # where delta_ut1 = DUT1
                            # valid range: -1 to 1 second (exclusive), error code 17

    delta_t = 69.184    # Difference between earth rotation time and terrestrial time
                            # https://en.wikipedia.org/wiki/International_Atomic_Time
                            # where delta_t = 32.184 + (TAI-UTC) - DUT1
                            # valid range: -8000 to 8000 seconds, error code: 7

    timezone = 0.0   # Observer time zone (negative west of Greenwich)
                            # valid range: -18   to   18 hours,   error code: 8

    elevation = 0.0  # Observer elevation [meters]
                      # valid range: -6500000 or higher meters,    error code: 11

    pressure = 1013.25   # Annual average local pressure [millibars]
                           # valid range:    0 to 5000 millibars,       error code: 12

    temperature = 10.0  # Annual average local temperature [degrees Celsius]
                          # valid range: -273 to 6000 degrees Celsius, error code; 13

    slope = 0.0      # Surface slope (measured from the horizontal plane)
                      # valid range: -360 to 360 degrees, error code: 14

    azm_rotation = 180.0   # Surface azimuth rotation (measured from south to projection of
                            #     surface normal on horizontal plane, negative east)
                            # valid range: -360 to 360 degrees, error code: 15

    atmos_refract = 0.5667   # Atmospheric refraction at sunrise and sunset (0.5667 deg is typical)
                              # valid range: -5   to   5 degrees, error code: 16

    # Calculated data
    ###########################################################################################

    jd = 0.0        #Julian day
    jc = 0.0         #Julian century

    jde = 0.0         #Julian ephemeris day
    jce = 0.0         #Julian ephemeris century
    jme = 0.0         #Julian ephemeris millennium

    l = 0.0           #earth heliocentric longitude [degrees]
    b = 0.0           #earth heliocentric latitude [degrees]
    r = 0.0           #earth radius vector [Astronomical Units, AU]

    theta = 0.0       #geocentric longitude [degrees]
    beta = 0.0        #geocentric latitude [degrees]

    x0 = 0.0          #mean elongation (moon-sun) [degrees]
    x1 = 0.0          #mean anomaly (sun) [degrees]
    x2 = 0.0          #mean anomaly (moon) [degrees]
    x3 = 0.0          #argument latitude (moon) [degrees]
    x4 = 0.0          #ascending longitude (moon) [degrees]

    del_psi = 0.0     #nutation longitude [degrees]
    del_epsilon = 0.0 #nutation obliquity [degrees]
    epsilon0 = 0.0    #ecliptic mean obliquity [arc seconds]
    epsilon = 0.0     #ecliptic true obliquity  [degrees]

    del_tau = 0.0     #aberration correction [degrees]
    lamda = 0.0       #apparent sun longitude [degrees]
    nu0 = 0.0         #Greenwich mean sidereal time [degrees]
    nu = 0.0          #Greenwich sidereal time [degrees]

    alpha = 0.0       #geocentric sun right ascension [degrees]
    delta = 0.0       #geocentric sun declination [degrees]

    h = 0.0           #observer hour angle [degrees]
    xi = 0.0          #sun equatorial horizontal parallax [degrees]
    del_alpha = 0.0   #sun right ascension parallax [degrees]
    delta_prime = 0.0 #topocentric sun declination [degrees]
    alpha_prime = 0.0 #topocentric sun right ascension [degrees]
    h_prime = 0.0     #topocentric local hour angle [degrees]

    e0 = 0.0          #topocentric elevation angle (uncorrected) [degrees]
    del_e = 0.0       #atmospheric refraction correction [degrees]
    e = 0.0           #topocentric elevation angle (corrected) [degrees]

    eot = 0.0         #equation of time [minutes]
    srha = 0.0        #sunrise hour angle [degrees]
    ssha = 0.0        #sunset hour angle [degrees]
    sta = 0.0          #sun transit altitude [degrees]

    zenith = 0.0       #topocentric zenith angle [degrees]
    azimuth_astro = 0.0#topocentric azimuth angle (westward from south) [for astronomers]
    azimuth = 0.0      #topocentric azimuth angle (eastward from north) [for navigators and solar radiation]
    incidence = 0.0    #surface incidence angle [degrees]

    suntransit = 0.0   #local sun transit time (or solar noon) [fractional hour]
    sunrise = 0.0      #local sunrise time (+/- 30 seconds) [fractional hour]
    sunset = 0.0        #local sunset time (+/- 30 seconds) [fractional hour]

    sun_ha = 0.0        # sun hour angle (spa.longitude - spa.h_prime)


def rad2deg(radians):
    return (180.0/math.pi)*radians
    
def deg2rad(degrees):
    return (math.pi/180.0)*degrees
        
def limit_degrees(degrees):
    degrees2 = degrees / 360.0
    limited = 360.0*(degrees2-math.floor(degrees2))
    if (limited < 0): limited += 360.0
    return limited
    
def limit_degrees180pm(degrees):
    degrees2 = degrees / 360.0
    limited = 360.0*(degrees2-math.floor(degrees2))
    if (limited < -180.0): limited += 360.0
    elif (limited >  180.0): limited -= 360.0
    return limited

def limit_degrees180(degrees):
    degrees2 = degrees / 180.0
    limited = 180.0*(degrees2-math.floor(degrees2))
    if (limited < 0): limited += 180.0
    return limited

def limit_minutes(minutes):
    limited = minutes
    if (limited < -20.0): limited += 1440.0
    elif (limited >  20.0): limited -= 1440.0
    return limited
    
def limit_zero2one(value):

    limited = value - math.floor(value)
    if (limited < 0): limited += 1.0
    return limited

def dayfrac_to_local_hr(dayfrac, timezone):
    return 24.0*limit_zero2one(dayfrac + timezone/24.0)


def third_order_polynomial(a, b, c, d, x):
    return ((a*x + b)*x + c)*x + d
    
def validate_inputs(input):
    if ((input.year        < -2000) or (input.year        > 6000)): return 1
    if ((input.month       < 1    ) or (input.month       > 12  )): return 2
    if ((input.day         < 1    ) or (input.day         > 31  )): return 3
    if ((input.hour        < 0    ) or (input.hour        > 24  )): return 4
    if ((input.minute      < 0    ) or (input.minute      > 59  )): return 5
    if ((input.second      < 0    ) or (input.second      >=60  )): return 6
    if ((input.pressure    < 0    ) or (input.pressure    > 5000)): return 12
    if ((input.temperature <= -273) or (input.temperature > 6000)): return 13
    if ((input.delta_ut1   <= -1  ) or (input.delta_ut1   >= 1  )): return 17
    if ((input.hour        == 24  ) and (input.minute      > 0   )): return 5
    if ((input.hour        == 24  ) and (input.second      > 0   )): return 6

    if (abs(input.delta_t)       > 8000    ): return 7
    if (abs(input.timezone)      > 18      ): return 8
    if (abs(input.longitude)     > 180     ): return 9
    if (abs(input.latitude)      > 90      ): return 10
    if (abs(input.atmos_refract) > 5       ): return 16
    if (input.elevation      < -6500000): return 11

    return 0
    

def julian_day(year, month, day, hour, minute, second, dut1, tz):
    
    day_decimal = day + (hour - tz + (minute + (second + dut1)/60.0)/60.0)/24.0

    if (month < 3):
        month += 12
        year -= 1
        
    julian_day = int(365.25*(year+4716.0)) + int(30.6001*(month+1)) + day_decimal - 1524.5

    if (julian_day > 2299160.0):
        a = int(year/100)
        julian_day += (2 - a + int(a/4))
        
    return julian_day
    

def julian_century(jd):
    return (jd-2451545.0)/36525.0
    

def julian_ephemeris_day(jd, delta_t):
    return jd+delta_t/86400.0
    

def julian_ephemeris_century(jde):
    return (jde - 2451545.0)/36525.0
    
def julian_ephemeris_millennium(jce):
    return (jce/10.0)
    
def earth_periodic_term_summation(terms, count, jme):

    sum = 0.0    
    for i in range(count):
        sum += terms[i][TERM_A]*math.cos(terms[i][TERM_B]+terms[i][TERM_C]*jme)
    return sum
    
def earth_values(term_sum, count, jme):

    sum = 0.0
    for i in range(count):
        sum += term_sum[i]*pow(jme, i)
    sum /= 1.0e8
    return sum
    

def earth_heliocentric_longitude(jme):
        
    sum = [0.0]*L_COUNT
    for i in range(L_COUNT):
        sum[i] = earth_periodic_term_summation(L_TERMS[i], l_subcount[i], jme)
    return limit_degrees(rad2deg(earth_values(sum, L_COUNT, jme)))

def earth_heliocentric_latitude(jme):
        
    sum = [0.0]*B_COUNT
    for i in range(B_COUNT):
        sum[i] = earth_periodic_term_summation(B_TERMS[i], b_subcount[i], jme)
    return rad2deg(earth_values(sum, B_COUNT, jme))

def earth_radius_vector(jme):
        
    sum = [0.0]*R_COUNT
    for i in range(R_COUNT):
        sum[i] = earth_periodic_term_summation(R_TERMS[i], r_subcount[i], jme)
    return earth_values(sum, R_COUNT, jme)

def geocentric_longitude(l):
    
    theta = l + 180.0
    if (theta >= 360.0): theta -= 360.0
    return theta
    
def geocentric_latitude(b):
    return -b

def mean_elongation_moon_sun(jce): 
    return third_order_polynomial(1.0/189474.0, -0.0019142, 445267.11148, 297.85036, jce)

def mean_anomaly_sun(jce):
    return third_order_polynomial(-1.0/300000.0, -0.0001603, 35999.05034, 357.52772, jce)
    
def mean_anomaly_moon(jce):
    return third_order_polynomial(1.0/56250.0, 0.0086972, 477198.867398, 134.96298, jce)
    
def argument_latitude_moon(jce):
    return third_order_polynomial(1.0/327270.0, -0.0036825, 483202.017538, 93.27191, jce)
    
def ascending_longitude_moon(jce):
    return third_order_polynomial(1.0/450000.0, 0.0020708, -1934.136261, 125.04452, jce)
    
def xy_term_summation(i, x):

    sum = 0.0
    for j in range(TERM_Y_COUNT):
        sum += x[j]*Y_TERMS[i][j]
    return sum
    
def nutation_longitude_and_obliquity(jce, x): 

    xy_term_sum = 0.0 
    sum_psi = 0.0
    sum_epsilon = 0.0

    for i in range(Y_COUNT):
        xy_term_sum  = deg2rad(xy_term_summation(i, x))
        sum_psi     += (PE_TERMS[i][TERM_PSI_A] + jce*PE_TERMS[i][TERM_PSI_B])*math.sin(xy_term_sum)
        sum_epsilon += (PE_TERMS[i][TERM_EPS_C] + jce*PE_TERMS[i][TERM_EPS_D])*math.cos(xy_term_sum)
        
    return (sum_psi / 36000000.0, sum_epsilon / 36000000.0)

def ecliptic_mean_obliquity(jme): 
    u = jme/10.0

    return 84381.448 + u*(-4680.93 + u*(-1.55 + u*(1999.25 + u*(-51.38 + u*(-249.67 +
                u*(  -39.05 + u*( 7.12 + u*(  27.87 + u*(  5.79 + u*2.45)))))))))
    
def ecliptic_true_obliquity(delta_epsilon, epsilon0): 
    return delta_epsilon + epsilon0/3600.0
    
def aberration_correction(r):
    return -20.4898 / (3600.0*r)
    
def apparent_sun_longitude(theta, delta_psi, delta_tau):
    return theta + delta_psi + delta_tau
    
def greenwich_mean_sidereal_time (jd, jc):
    return limit_degrees(280.46061837 + 360.98564736629 * (jd - 2451545.0) +
                jc*jc*(0.000387933 - jc/38710000.0))

def greenwich_sidereal_time (nu0, delta_psi, epsilon):
    return nu0 + delta_psi*math.cos(deg2rad(epsilon))
    
def geocentric_right_ascension(lamda, epsilon, beta):
    lamda_rad   = deg2rad(lamda)
    epsilon_rad = deg2rad(epsilon)

    return limit_degrees(rad2deg(math.atan2(math.sin(lamda_rad)*math.cos(epsilon_rad) -
                math.tan(deg2rad(beta))*math.sin(epsilon_rad), math.cos(lamda_rad))))
    
def geocentric_declination(beta, epsilon, lamda): 
    beta_rad    = deg2rad(beta)
    epsilon_rad = deg2rad(epsilon)

    return rad2deg(math.asin(math.sin(beta_rad)*math.cos(epsilon_rad) +
        math.cos(beta_rad)*math.sin(epsilon_rad)*math.sin(deg2rad(lamda))))
    
def observer_hour_angle(nu, longitude, alpha_deg):
    return limit_degrees(nu + longitude - alpha_deg)
    
def sun_equatorial_horizontal_parallax(r):
    return 8.794 / (3600.0 * r)
    
def right_ascension_parallax_and_topocentric_dec(latitude, elevation, xi, h, delta):
    
    lat_rad   = deg2rad(latitude)
    xi_rad    = deg2rad(xi)
    h_rad     = deg2rad(h)
    delta_rad = deg2rad(delta)
    u = math.atan(0.99664719 * math.tan(lat_rad))
    y = 0.99664719 * math.sin(u) + elevation*math.sin(lat_rad)/6378140.0
    x =              math.cos(u) + elevation*math.cos(lat_rad)/6378140.0

    delta_alpha_rad = math.atan2(-x*math.sin(xi_rad)*math.sin(h_rad),
            math.cos(delta_rad) - x*math.sin(xi_rad)*math.cos(h_rad))

    delta_prime2 = rad2deg(math.atan2((math.sin(delta_rad) - y*math.sin(xi_rad))*math.cos(delta_alpha_rad),
        math.cos(delta_rad) - x*math.sin(xi_rad)*math.cos(h_rad)))

    delta_alpha2 = rad2deg(delta_alpha_rad)

    return (delta_alpha2, delta_prime2)
    

def topocentric_right_ascension(alpha_deg, delta_alpha):
    return alpha_deg + delta_alpha
    
def topocentric_local_hour_angle(h, delta_alpha):
    return h - delta_alpha
    
def topocentric_elevation_angle(latitude, delta_prime, h_prime): 
    
    lat_rad         = deg2rad(latitude)
    delta_prime_rad = deg2rad(delta_prime)

    return rad2deg(math.asin(math.sin(lat_rad)*math.sin(delta_prime_rad) +
            math.cos(lat_rad)*math.cos(delta_prime_rad)*math.cos(deg2rad(h_prime))))

def atmospheric_refraction_correction(pressure, temperature, atmos_refract, e0):
    
    del_e = 0.0

    if (e0 >= -1*(SUN_RADIUS + atmos_refract)) :
        del_e = (pressure / 1010.0) * (283.0 / (273.0 + temperature))*1.02 / (60.0*math.tan(deg2rad(e0 + 10.3/(e0 + 5.11))))
    
    return del_e
    
def topocentric_elevation_angle_corrected(e0, delta_e):
    return e0 + delta_e
    
def topocentric_zenith_angle(e): 
    return 90.0 - e
    
def topocentric_azimuth_angle_astro(h_prime, latitude, delta_prime):
    h_prime_rad = deg2rad(h_prime)
    lat_rad     = deg2rad(latitude)

    return limit_degrees(rad2deg(math.atan2(math.sin(h_prime_rad),
            math.cos(h_prime_rad)*math.sin(lat_rad) - math.tan(deg2rad(delta_prime))*math.cos(lat_rad))))
    
def topocentric_azimuth_angle(azimuth_astro):
    return limit_degrees(azimuth_astro + 180.0)

def sun_mean_longitude(jme):
    return limit_degrees(280.4664567 + jme*(360007.6982779 + jme*(0.03032028 +
                jme*(1/49931.0   + jme*(-1/15300.0     + jme*(-1/2000000.0))))))
    
def surface_incidence_angle(zenith, azimuth_astro, azm_rotation, slope):

    zenith_rad = deg2rad(zenith)
    slope_rad  = deg2rad(slope)

    return rad2deg(math.acos(math.cos(zenith_rad)*math.cos(slope_rad)  +
                        math.sin(slope_rad )*math.sin(zenith_rad) * math.cos(deg2rad(azimuth_astro - azm_rotation))))

def eot(m, alpha, del_psi, epsilon):
    return limit_minutes(4.0*(m - 0.0057183 - alpha + del_psi*math.cos(deg2rad(epsilon))))
    
def approx_sun_transit_time(alpha_zero, longitude, nu):
    return (alpha_zero - longitude - nu) / 360.0

def sun_hour_angle_at_rise_set(latitude, delta_zero, h0_prime):

    h0             = -99999
    latitude_rad   = deg2rad(latitude)
    delta_zero_rad = deg2rad(delta_zero)
    argument       = (math.sin(deg2rad(h0_prime)) - 
                        math.sin(latitude_rad)*math.sin(delta_zero_rad)) / (math.cos(latitude_rad)*math.cos(delta_zero_rad))

    if (abs(argument) <= 1): h0 = limit_degrees180(rad2deg(math.acos(argument)))

    return h0


def approx_sun_rise_and_set(m_rts, h0):

    h0_dfrac = h0/360.0

    m_rts[SUN_RISE]    = limit_zero2one(m_rts[SUN_TRANSIT] - h0_dfrac)
    m_rts[SUN_SET]     = limit_zero2one(m_rts[SUN_TRANSIT] + h0_dfrac)
    m_rts[SUN_TRANSIT] = limit_zero2one(m_rts[SUN_TRANSIT])

def rts_alpha_delta_prime(ad, n):

    a = ad[JD_ZERO] - ad[JD_MINUS]
    b = ad[JD_PLUS] - ad[JD_ZERO]

    if (abs(a) >= 2.0): a = limit_zero2one(a)
    if (abs(b) >= 2.0): b = limit_zero2one(b)

    return ad[JD_ZERO] + n * (a + b + (b-a)*n)/2.0


def rts_sun_altitude(latitude, delta_prime, h_prime):

    latitude_rad    = deg2rad(latitude)
    delta_prime_rad = deg2rad(delta_prime)

    return rad2deg(math.asin(math.sin(latitude_rad)*math.sin(delta_prime_rad) +
                        math.cos(latitude_rad)*math.cos(delta_prime_rad)*math.cos(deg2rad(h_prime))))


def sun_rise_and_set(m_rts, h_rts, delta_prime, latitude, h_prime, h0_prime, sun):
    return m_rts[sun] + (h_rts[sun] - h0_prime) / (360.0*math.cos(deg2rad(delta_prime[sun]))*math.cos(deg2rad(latitude))*math.sin(deg2rad(h_prime[sun])))

#
# Calculate required SPA parameters to get the right ascension (alpha) and declination (delta)
# Note: JD must be already calculated and in structure
#
def calculate_geocentric_sun_right_ascension_and_declination(data):
    
    x = [0.0]*TERM_X_COUNT

    data.jc = julian_century(data.jd)

    data.jde = julian_ephemeris_day(data.jd, data.delta_t)
    data.jce = julian_ephemeris_century(data.jde)
    data.jme = julian_ephemeris_millennium(data.jce)

    data.l = earth_heliocentric_longitude(data.jme)
    data.b = earth_heliocentric_latitude(data.jme)
    data.r = earth_radius_vector(data.jme)

    data.theta = geocentric_longitude(data.l)
    data.beta  = geocentric_latitude(data.b)

    data.x0 = mean_elongation_moon_sun(data.jce)
    data.x1 = mean_anomaly_sun(data.jce)
    data.x2 = mean_anomaly_moon(data.jce)
    data.x3 = argument_latitude_moon(data.jce)
    data.x4 = ascending_longitude_moon(data.jce)

    x[TERM_X0] = data.x0
    x[TERM_X1] = data.x1
    x[TERM_X2] = data.x2
    x[TERM_X3] = data.x3
    x[TERM_X4] = data.x4

    (del_psi, del_epsilon) = nutation_longitude_and_obliquity(data.jce, x)
    data.del_psi = del_psi
    data.del_epsilon = del_epsilon

    data.epsilon0 = ecliptic_mean_obliquity(data.jme)
    data.epsilon  = ecliptic_true_obliquity(data.del_epsilon, data.epsilon0)

    data.del_tau   = aberration_correction(data.r)
    data.lamda     = apparent_sun_longitude(data.theta, data.del_psi, data.del_tau)
    data.nu0       = greenwich_mean_sidereal_time (data.jd, data.jc)
    data.nu        = greenwich_sidereal_time (data.nu0, data.del_psi, data.epsilon)

    data.alpha = geocentric_right_ascension(data.lamda, data.epsilon, data.beta)
    data.delta = geocentric_declination(data.beta, data.epsilon, data.lamda)
    

## Calculate Equation of Time (EOT) and Sun Rise, Transit, & Set (RTS)

def calculate_eot_and_sun_rise_transit_set(data):

    sun_rts = copy.copy(data)
    alpha = [0.0]*JD_COUNT
    delta = [0.0]*JD_COUNT
    m_rts = [0.0]*SUN_COUNT
    nu_rts = [0.0]*SUN_COUNT
    h_rts = [0.0]*SUN_COUNT
    alpha_prime = [0.0]*SUN_COUNT
    delta_prime = [0.0]*SUN_COUNT
    h_prime = [0.0]*SUN_COUNT
    h0_prime = -1*(SUN_RADIUS + data.atmos_refract);
    

    m = sun_mean_longitude(data.jme)
    data.eot = eot(m, data.alpha, data.del_psi, data.epsilon)

    sun_rts.hour = 0
    sun_rts.minute = 0
    sun_rts.second = 0
    sun_rts.delta_ut1 = 0.0
    sun_rts.timezone = 0.0

    sun_rts.jd = julian_day (sun_rts.year,   sun_rts.month,  sun_rts.day,       sun_rts.hour,
	 	                     sun_rts.minute, sun_rts.second, sun_rts.delta_ut1, sun_rts.timezone)

    calculate_geocentric_sun_right_ascension_and_declination(sun_rts)
    nu = sun_rts.nu

    sun_rts.delta_t = 0
    sun_rts.jd -= 1
    for i in range(JD_COUNT):
        calculate_geocentric_sun_right_ascension_and_declination(sun_rts)
        alpha[i] = sun_rts.alpha
        delta[i] = sun_rts.delta
        sun_rts.jd += 1

    m_rts[SUN_TRANSIT] = approx_sun_transit_time(alpha[JD_ZERO], data.longitude, nu)
    h0 = sun_hour_angle_at_rise_set(data.latitude, delta[JD_ZERO], h0_prime)

    if (h0 >= 0):
        approx_sun_rise_and_set(m_rts, h0)

        for i in range(SUN_COUNT):
            nu_rts[i]      = nu + 360.985647*m_rts[i]
            n              = m_rts[i] + data.delta_t/86400.0
            alpha_prime[i] = rts_alpha_delta_prime(alpha, n)
            delta_prime[i] = rts_alpha_delta_prime(delta, n)
            h_prime[i]     = limit_degrees180pm(nu_rts[i] + data.longitude - alpha_prime[i])
            h_rts[i]       = rts_sun_altitude(data.latitude, delta_prime[i], h_prime[i])
    
        data.srha = h_prime[SUN_RISE]
        data.ssha = h_prime[SUN_SET]
        data.sta  = h_rts[SUN_TRANSIT]

        data.suntransit = dayfrac_to_local_hr(m_rts[SUN_TRANSIT] - h_prime[SUN_TRANSIT] / 360.0, data.timezone)
        data.sunrise = dayfrac_to_local_hr(sun_rise_and_set(m_rts, h_rts, delta_prime, data.latitude, h_prime, h0_prime, SUN_RISE), data.timezone)
        data.sunset  = dayfrac_to_local_hr(sun_rise_and_set(m_rts, h_rts, delta_prime, data.latitude, h_prime, h0_prime, SUN_SET),  data.timezone)

    else:
        data.srha = -99999
        data.ssha = -99999
        data.sta = -99999
        data.suntransit = -99999
        data.sunrise = -99999
        data.sunset= -99999

#
# Main function
#
def calculate(data):

    result = validate_inputs(data)

    if (result == 0):
        data.jd = julian_day(data.year, data.month,  data.day, data.hour,
            data.minute, data.second, data.delta_ut1, data.timezone)

        calculate_geocentric_sun_right_ascension_and_declination(data)

        data.h  = observer_hour_angle(data.nu, data.longitude, data.alpha)
        data.xi = sun_equatorial_horizontal_parallax(data.r)

        (del_alpha, delta_prime) = right_ascension_parallax_and_topocentric_dec(
                                            data.latitude, data.elevation, data.xi,
                                            data.h, data.delta)

        data.del_alpha = del_alpha
        data.delta_prime = delta_prime

        data.alpha_prime = topocentric_right_ascension(data.alpha, data.del_alpha)
        data.h_prime     = topocentric_local_hour_angle(data.h, data.del_alpha)
        data.sun_ha       = limit_degrees180pm(data.longitude-data.h_prime)

        data.e0      = topocentric_elevation_angle(data.latitude, data.delta_prime, data.h_prime)
        data.del_e   = atmospheric_refraction_correction(data.pressure, data.temperature,
                                data.atmos_refract, data.e0)
        data.e       = topocentric_elevation_angle_corrected(data.e0, data.del_e)

        data.zenith        = topocentric_zenith_angle(data.e)
        data.azimuth_astro = topocentric_azimuth_angle_astro(data.h_prime, data.latitude, data.delta_prime)
        data.azimuth       = topocentric_azimuth_angle(data.azimuth_astro)

        data.incidence  = surface_incidence_angle(data.zenith, data.azimuth_astro, data.azm_rotation, data.slope)

        calculate_eot_and_sun_rise_transit_set(data)

    return result
    
####################
