import SudokuBoard
import Variable
import Domain
import Trail
import Constraint
import ConstraintNetwork
import time
import random

class BTSolver:

    # ==================================================================
    # Constructors
    # ==================================================================

    def __init__ ( self, gb, trail, val_sh, var_sh, cc ):
        self.network = ConstraintNetwork.ConstraintNetwork(gb)
        self.hassolution = False
        self.gameboard = gb
        self.trail = trail

        self.varHeuristics = var_sh
        self.valHeuristics = val_sh
        self.cChecks = cc

    # ==================================================================
    # Consistency Checks
    # ==================================================================

    # Basic consistency check, no propagation done
    def assignmentsCheck ( self ):
        for c in self.network.getConstraints():
            if not c.isConsistent():
                return False
        return True

    """
        Part 1 TODO: Implement the Forward Checking Heuristic

        This function will do both Constraint Propagation and check
        the consistency of the network

        (1) If a variable is assigned then eliminate that value from
            the square's neighbors.

        Note: remember to trail.push variables before you assign them
        Return: a tuple of a dictionary and a bool. The dictionary contains all MODIFIED variables, mapped to their MODIFIED domain.
                The bool is true if assignment is consistent, false otherwise.
    """
    def forwardChecking ( self ):
        if not self.trail.trailStack:
            return ({}, True)
        
        v = self.trail.trailStack[-1][0]
        assigned_val = v.getAssignment()
        modified_vars = {}

        for neighbor in self.network.getNeighborsOfVariable(v):
            if neighbor.isAssigned():
                if neighbor.getAssignment() == assigned_val:
                    return (modified_vars, False)
            else:
                if neighbor.getDomain().contains(assigned_val):
                    self.trail.push(neighbor) 
                    neighbor.removeValueFromDomain(assigned_val)
                    modified_vars[neighbor] = neighbor.getDomain()
                    
                    if neighbor.getDomain().isEmpty():
                        return (modified_vars, False)

        return (modified_vars, True)

    # =================================================================
	# Arc Consistency
	# =================================================================
    def arcConsistency( self ):
        assignedVars = []
        for c in self.network.constraints:
            for v in c.vars:
                if v.isAssigned():
                    assignedVars.append(v)
        while len(assignedVars) != 0:
            av = assignedVars.pop(0)
            for neighbor in self.network.getNeighborsOfVariable(av):
                if neighbor.isChangeable and not neighbor.isAssigned() and neighbor.getDomain().contains(av.getAssignment()):
                    neighbor.removeValueFromDomain(av.getAssignment())
                    if neighbor.domain.size() == 1:
                        neighbor.assignValue(neighbor.domain.values[0])
                        assignedVars.append(neighbor)

    
    """
        Part 2 TODO: Implement both of Norvig's Heuristics

        This function will do both Constraint Propagation and check
        the consistency of the network

        (1) If a variable is assigned then eliminate that value from
            the square's neighbors.

        (2) If a constraint has only one possible place for a value
            then put the value there.

        Note: remember to trail.push variables before you assign them
        Return: a pair of a dictionary and a bool. The dictionary contains all variables 
		        that were ASSIGNED during the whole NorvigCheck propagation, and mapped to the values that they were assigned.
                The bool is true if assignment is consistent, false otherwise.
    """
    def norvigCheck ( self ):
        if not self.trail.trailStack:
            return ({}, True)
        v= self.trail.trailStack[-1][0]
        assigned_val = v.getAssignment()
        assigned_vars = {v: assigned_val}
        for neighbor in self.network.getNeighborsOfVariable(v):
            if neighbor.isAssigned():
                if neighbor.getAssignment() == assigned_val:
                    return (assigned_vars, False)
            else:
                if neighbor.getDomain().contains(assigned_val):
                    self.trail.push(neighbor) 
                    neighbor.removeValueFromDomain(assigned_val)
                    
                    if neighbor.getDomain().isEmpty():
                        return (assigned_vars, False)
        for constraint in self.network.getConstraints():
            for val in range(1, self.gameboard.N + 1):
                possible_vars = []
                value_assigned = False
                for var in constraint.vars:
                    if var.isAssigned() and var.getAssignment() == val:
                        value_assigned = True
                        break
                    elif not var.isAssigned() and var.getDomain().contains(val):
                        possible_vars.append(var)
                if value_assigned:
                    continue
                if len(possible_vars) == 0:
                    return (assigned_vars, False)
                elif len(possible_vars) == 1:
                    var_to_assign = possible_vars[0]
                    self.trail.push(var_to_assign)
                    var_to_assign.assignValue(val)
                    assigned_vars[var_to_assign] = val
                    for neighbor in self.network.getNeighborsOfVariable(var_to_assign):
                        if neighbor.isAssigned():
                            if neighbor.getAssignment() == val:
                                return (assigned_vars, False)
                        else:
                            if neighbor.getDomain().contains(val):
                                self.trail.push(neighbor) 
                                neighbor.removeValueFromDomain(val)
                                if neighbor.getDomain().isEmpty():
                                    return (assigned_vars, False)
                    
        return (assigned_vars, True)

    """
         Optional TODO: Implement your own advanced Constraint Propagation

         Completing the three tourn heuristic will automatically enter
         your program into a tournament.
     """
    def getTournCC ( self ):
        if not self.trail.trailStack:
            return ({}, True)
        v= self.trail.trailStack[-1][0]
        assigned_val = v.getAssignment()
        assigned_vars = {v: assigned_val}
        for neighbor in self.network.getNeighborsOfVariable(v):
            if neighbor.isAssigned():
                if neighbor.getAssignment() == assigned_val:
                    return (assigned_vars, False)
            else:
                if neighbor.getDomain().contains(assigned_val):
                    self.trail.push(neighbor) 
                    neighbor.removeValueFromDomain(assigned_val)
                    
                    if neighbor.getDomain().isEmpty():
                        return (assigned_vars, False)
        for constraint in self.network.getConstraints():
            for val in range(1, self.gameboard.N + 1):
                possible_vars = []
                value_assigned = False
                for var in constraint.vars:
                    if var.isAssigned() and var.getAssignment() == val:
                        value_assigned = True
                        break
                    elif not var.isAssigned() and var.getDomain().contains(val):
                        possible_vars.append(var)
                if value_assigned:
                    continue
                if len(possible_vars) == 0:
                    return (assigned_vars, False)
                elif len(possible_vars) == 1:
                    var_to_assign = possible_vars[0]
                    self.trail.push(var_to_assign)
                    var_to_assign.assignValue(val)
                    assigned_vars[var_to_assign] = val
                    for neighbor in self.network.getNeighborsOfVariable(var_to_assign):
                        if neighbor.isAssigned():
                            if neighbor.getAssignment() == val:
                                return (assigned_vars, False)
                        else:
                            if neighbor.getDomain().contains(val):
                                self.trail.push(neighbor) 
                                neighbor.removeValueFromDomain(val)
                                if neighbor.getDomain().isEmpty():
                                    return (assigned_vars, False)
        for constraint in self.network.getConstraints():
            unassigned_vars = [var for var in constraint.vars if not var.isAssigned()]
            pairs = [var for var in unassigned_vars if var.getDomain().size() == 2]
            for i in range(len(pairs)):
                for j in range(i + 1, len(pairs)):
                    if pairs[i].getDomain().values == pairs[j].getDomain().values:
                        var1  = pairs[i]
                        var2  = pairs[j]
                        if var1.getDomain().values[0] == var2.getDomain().values[0]:
                            val1= var1.getDomain().values[0]
                            val2= var1.getDomain().values[1]
                        for var in unassigned_vars:
                            if var != var1 and var != var2 and var.getDomain().contains(val1):
                                self.trail.push(var)
                                var.removeValueFromDomain(val1)
                                if var.getDomain().isEmpty():
                                    return (assigned_vars, False)
                            if var != var1 and var != var2 and var.getDomain().contains(val2):
                                self.trail.push(var)
                                var.removeValueFromDomain(val2)
                                if var.getDomain().isEmpty():
                                    return (assigned_vars, False)
                        
                    
        return (assigned_vars, True)

    # ==================================================================
    # Variable Selectors
    # ==================================================================

    # Basic variable selector, returns first unassigned variable
    def getfirstUnassignedVariable ( self ):
        for v in self.network.variables:
            if not v.isAssigned():
                return v

        # Everything is assigned
        return None

    """
        Part 1 TODO: Implement the Minimum Remaining Value Heuristic

        Return: The unassigned variable with the smallest domain
    """
    def getMRV ( self ):
        best_var = None
        min_size = float('inf')

        for v in self.network.variables:
            if not v.isAssigned():
                domain_size = v.getDomain().size()
                if domain_size < min_size:
                    min_size = domain_size
                    best_var = v
        return best_var
    
    def MRVwithTieBreaker ( self ):
        best_var = None
        min_size = float('inf')
        max_degree = -1
        for v in self.network.variables:
            if not v.isAssigned():
                domain_size = v.getDomain().size()
                if domain_size < min_size:
                    min_size = domain_size
                    best_var = v
                    max_degree=0
                    for neighbor in self.network.getNeighborsOfVariable(v):
                        if not neighbor.isAssigned():
                            max_degree += 1
                elif domain_size == min_size:
                    degree = 0
                    for neighbor in self.network.getNeighborsOfVariable(v):
                        if not neighbor.isAssigned():
                            degree += 1
                    if degree > max_degree:
                        best_var = v
                        max_degree = degree
        return (best_var, max_degree)

    """
         Optional TODO: Implement your own advanced Variable Heuristic

         Completing the three tourn heuristic will automatically enter
         your program into a tournament.
     """
    def getTournVar ( self ):
        return self.MRVwithTieBreaker()[0]

    # ==================================================================
    # Value Selectors
    # ==================================================================

    # Default Value Ordering
    def getValuesInOrder ( self, v ):
        values = v.domain.values
        return sorted( values )

    """
        Part 1 TODO: Implement the Least Constraining Value Heuristic

        The Least constraining value is the one that will knock the least
        values out of it's neighbors domain.

        Return: A list of v's domain sorted by the LCV heuristic
                The LCV is first and the MCV is last
    """
    def getValuesLCVOrder ( self, v ):
        values= v.domain.values
        lcv_values = []
        for val in values:
            count = 0
            for neighbor in self.network.getNeighborsOfVariable(v):
                if not neighbor.isAssigned() and neighbor.getDomain().contains(val):
                    count += 1
            lcv_values.append((val, count))    

        lcv_values.sort(key=lambda x: x[1])
        return [val for val, count in lcv_values]

    """
         Optional TODO: Implement your own advanced Value Heuristic

         Completing the three tourn heuristic will automatically enter
         your program into a tournament.
     """
    def getTournVal ( self, v ):
        return self.getValuesLCVOrder(v)

    # ==================================================================
    # Engine Functions
    # ==================================================================

    def solve ( self, time_left=600):
        if time_left <= 60:
            return -1

        start_time = time.time()
        if self.hassolution:
            return 0

        # Variable Selection
        v = self.selectNextVariable()

        # check if the assigment is complete
        if ( v == None ):
            # Success
            self.hassolution = True
            return 0

        # Attempt to assign a value
        for i in self.getNextValues( v ):

            # Store place in trail and push variable's state on trail
            self.trail.placeTrailMarker()
            self.trail.push( v )

            # Assign the value
            v.assignValue( i )

            # Propagate constraints, check consistency, recur
            if self.checkConsistency():
                elapsed_time = time.time() - start_time 
                new_start_time = time_left - elapsed_time
                if self.solve(time_left=new_start_time) == -1:
                    return -1
                
            # If this assignment succeeded, return
            if self.hassolution:
                return 0

            # Otherwise backtrack
            self.trail.undo()
        
        return 0

    def checkConsistency ( self ):
        if self.cChecks == "forwardChecking":
            return self.forwardChecking()[1]

        if self.cChecks == "norvigCheck":
            return self.norvigCheck()[1]

        if self.cChecks == "tournCC":
            return self.getTournCC()[1]

        else:
            return self.assignmentsCheck()

    def selectNextVariable ( self ):
        if self.varHeuristics == "MinimumRemainingValue":
            return self.getMRV()

        if self.varHeuristics == "MRVwithTieBreaker":
            return self.MRVwithTieBreaker()[0]

        if self.varHeuristics == "tournVar":
            return self.getTournVar()

        else:
            return self.getfirstUnassignedVariable()

    def getNextValues ( self, v ):
        if self.valHeuristics == "LeastConstrainingValue":
            return self.getValuesLCVOrder( v )

        if self.valHeuristics == "tournVal":
            return self.getTournVal( v )

        else:
            return self.getValuesInOrder( v )

    def getSolution ( self ):
        return self.network.toSudokuBoard(self.gameboard.p, self.gameboard.q)
