package com.robinklaassen.aoc2015.Day15;

import org.ojalgo.netio.BasicLogger;
import org.ojalgo.optimisation.Expression;
import org.ojalgo.optimisation.ExpressionsBasedModel;
import org.ojalgo.optimisation.Optimisation;
import org.ojalgo.optimisation.Variable;

public class Main {

    /**
     * Sugar: capacity 3, durability 0, flavor 0, texture -3, calories 2
     * Sprinkles: capacity -3, durability 3, flavor 0, texture 0, calories 9
     * Candy: capacity -1, durability 0, flavor 4, texture 0, calories 1
     * Chocolate: capacity 0, durability 0, flavor -2, texture 2, calories 8
     */

    public static void main(String[] args) {
        // Part one?

        ExpressionsBasedModel model = new ExpressionsBasedModel();

        Variable sugar = model.addVariable("Sugar").lower(0).upper(100).integer(true);
        Variable sprinkles = model.addVariable("Sprinkles").lower(0).upper(100).integer(true);
        Variable candy = model.addVariable("Candy").lower(0).upper(100).integer(true);
        Variable chocolate = model.addVariable("Chocolate").lower(0).upper(100).integer(true);

        Expression teaspoons = model.addExpression("Teaspoons").lower(100).upper(100);
        teaspoons.set(sugar, 1).set(sprinkles, 1).set(candy, 1).set(chocolate, 1);

        Expression capacity = model.addExpression("Capacity").lower(0).weight(1);
        capacity.set(sugar, 3).set(sprinkles, -3).set(candy, -1).set(chocolate, 0);

        Expression durability = model.addExpression("Durability").lower(0).weight(1);
        durability.set(sugar, 0).set(sprinkles, 3).set(candy, 0).set(chocolate, 0);

        Expression flavor = model.addExpression("Flavor").lower(0).weight(1);
        flavor.set(sugar, 0).set(sprinkles, 0).set(candy, 4).set(chocolate, -2);

        Expression texture = model.addExpression("Texture").lower(0).weight(1);
        texture.set(sugar, -3).set(sprinkles, 0).set(candy, 0).set(chocolate, 2);

        Optimisation.Result result = model.maximise();

        BasicLogger.debug(result);
        BasicLogger.debug(model);
    }
}
