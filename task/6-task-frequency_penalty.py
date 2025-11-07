from task.app.main import run

# TODO:
#  Try `frequency_penalty` parameter.
#  Positive values penalize new tokens based on their existing frequency in the text so far, decreasing the model's
#  likelihood to repeat the same line verbatim. Higher values == less repetitive text.
#       Range: -2.0 to 2.0
#       Default: 0.0
#  User massage: Explain the water cycle in simple terms for children

run(
    deployment_name='gpt-4o',
    print_request=False,
    print_only_content=True,
    frequency_penalty=2.0
    # TODO:
    #  Use `frequency_penalty` parameter with different range (-2.0 to 2.0).
)

# Pay attention that when we set for `gpt-4o` frequency_penalty as -2.0 - the request is running too long,
# and in the result we can get something strange (such as repetitive words in the end).
# Copy the results and then check with separate request and ask LLM where is more repetitive blocks in texts.
# For Anthropic and Gemini this parameter will be ignored

# results

# 0.0
#
# The water cycle shows how water moves around the Earth, always changing but never running out. It works like this:
#
# 1. **Evaporation**: When the sun heats up water in rivers, lakes, or oceans, the water turns into a gas called water vapor and rises into the air.
# 2. **Condensation**: In the cooler air up high, the water vapor turns back into tiny drops of water, forming clouds.
# 3. **Precipitation**: When the clouds get heavy with water, it falls back to Earth as rain, snow, or hail.
# 4. **Collection**: The water gathers in rivers, lakes, and oceans or soaks into the ground, ready to start the cycle again.
#
# It's nature's way of keeping water moving!
#
# -1.0 - LLM have chosen it as most repetitive
#
# The water cycle is how water moves around the Earth. It has four main steps:
#
# 1. **Evaporation**: The sun heats up water in rivers, lakes, and oceans, turning it into water vapor (a gas) that rises into the air.
# 2. **Condensation**: The water vapor cools down in the sky and turns into tiny water droplets, forming clouds.
# 3. **Precipitation**: When the clouds get too full, the water falls back to the Earth as rain, snow, or hail.
# 4. **Collection**: The water collects in rivers, lakes, and oceans, and the cycle starts again!
#
# It's like water is on a never-ending journey, moving, changing, and recycling.
#
# 1.0
#
# The water cycle is how water moves around Earth. It has four main steps:
#
# 1. **Evaporation**: The Sun heats up water in rivers, lakes, and oceans, turning it into a gas called water vapor that rises into the air.
# 2. **Condensation**: In the sky, the water vapor cools down and turns back into tiny drops of liquid water, forming clouds.
# 3. **Precipitation**: When clouds get heavy with lots of water drops, they fall back to Earth as rain, snow, or hail.
# 4. **Collection**: The rain or melted snow gathers in rivers, lakes, oceans—or gets absorbed into the ground—ready to start the cycle again.
#
# This process keeps Earth's water moving constantly!
#
# 2.0
#
# The water cycle shows how water moves around our Earth. Here's how it works:
#
# 1. **Evaporation**: The sun heats up water from rivers, lakes, and oceans, turning it into a gas called vapor that goes up into the sky.
# 2. **Condensation**: In the sky, the vapor cools down and turns back into tiny drops of liquid to form clouds.
# 3. **Precipitation**: When clouds get too full of water droplets, they fall back to Earth as rain or snow.
# 4. **Collection**: The fallen water collects in rivers, lakes, or soaks into the ground—and then starts all over again!
#
# It’s like nature’s way of recycling water!